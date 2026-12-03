"""Wait for the browser's actual service-worker state during release acceptance."""
from time import monotonic
from urllib.parse import urljoin

from playwright.sync_api import Error


def wait_for_worker(page, expression, *, arg=None, timeout=60_000):
    # WebKit may throttle a background observer after the last controlled
    # client closes. Keep the observer visible during natural activation.
    webkit = page.context.browser.browser_type.name == 'webkit'
    if webkit:
        page.bring_to_front()
        timeout = max(timeout, 120_000)
    deadline = monotonic() + timeout / 1000
    next_observe = monotonic() + 5
    while monotonic() < deadline:
        # Evaluate the resolved value; do not treat a Promise as a pass.
        if page.evaluate(expression, arg):
            return
        if webkit and monotonic() >= next_observe:
            page.bring_to_front()
            next_observe = monotonic() + 5
        page.wait_for_timeout(500 if webkit else 250)
    state = page.evaluate("""async () => ({
        visibility: document.visibilityState,
        controller: navigator.serviceWorker.controller?.state || null,
        registrations: (await navigator.serviceWorker.getRegistrations()).map(r => ({
            scope: r.scope, active: r.active?.state || null,
            waiting: r.waiting?.state || null, installing: r.installing?.state || null
        })),
        caches: await caches.keys()
    })""")
    raise AssertionError(f'Service worker did not reach the expected state: {expression}; observed={state}')


def acquire_first_worker(page, url, timeout=90_000):
    """Acquire the first worker without force activation or altering caches."""
    context = page.context
    # Old Xi shells on WebKit may remain uncontrolled in the bootstrap tab.
    # Close that tab while an out-of-scope page keeps the context running.
    if context.browser.browser_type.name == 'webkit':
        probe = context.new_page()
        probe.bring_to_front()
        probe.goto(urljoin(url, '../probe.html'), wait_until='domcontentloaded')
        assert probe.evaluate('navigator.serviceWorker.controller === null')
        page.close()
        page = context.new_page()
        page.bring_to_front()
        page.goto(url, wait_until='domcontentloaded')
        probe.close()
    page.bring_to_front()
    deadline = monotonic() + timeout / 1000
    next_navigation = monotonic() + 5
    state = None
    while monotonic() < deadline:
        try:
            state = page.evaluate("""async () => {
                const r = await navigator.serviceWorker.getRegistration();
                return {controlled: navigator.serviceWorker.controller?.state === 'activated',
                    active: r?.active?.state === 'activated' && !r.installing && !r.waiting};
            }""")
            if state['controlled']:
                return page
            if state['active'] and monotonic() >= next_navigation:
                page.goto(url, wait_until='domcontentloaded')
                next_navigation = monotonic() + 5
        except Error as exc:
            if 'Execution context was destroyed' not in str(exc):
                raise
        page.wait_for_timeout(250)
    raise AssertionError(f'No controlling service worker for {url}: {state}')
