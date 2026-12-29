"""Wait for the browser's actual service-worker state during release acceptance."""
from time import monotonic
from urllib.parse import urljoin

from playwright.sync_api import Error


def wait_for_worker(page, expression, *, arg=None, timeout=60_000):
    deadline = monotonic() + timeout / 1000
    while monotonic() < deadline:
        if page.evaluate(expression, arg):
            return
        page.wait_for_timeout(250)
    # Preserve strict failure, but expose which registration/cache stalled.
    diagnostic = page.evaluate("""async scope => {
        const registrations = await navigator.serviceWorker.getRegistrations();
        const state = w => w ? {state: w.state, script: w.scriptURL} : null;
        return {url: location.href, controller: state(navigator.serviceWorker.controller),
            registrations: registrations.map(r => ({scope:r.scope, installing:state(r.installing),
                waiting:state(r.waiting), active:state(r.active)})),
            caches: await caches.keys()};
    }""", arg)
    raise AssertionError(f'Service worker did not reach the expected state: {expression}; state={diagnostic}')


def acquire_first_worker(page, url, timeout=90_000):
    """Acquire the first worker without force activation or altering caches."""
    context = page.context
    # Old Xi shells on WebKit may remain uncontrolled in the bootstrap tab.
    # Close that tab while an out-of-scope page keeps the context running.
    if context.browser.browser_type.name == 'webkit':
        probe = context.new_page()
        probe.goto(urljoin(url, '../probe.html'), wait_until='domcontentloaded')
        assert probe.evaluate('navigator.serviceWorker.controller === null')
        page.close()
        page = context.new_page()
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


def leave_worker_scope(page, url):
    """Model leaving the old lobby before checking natural worker activation.

    A background tab close can leave stale WebKit clients in the browser's
    lifecycle machinery. Navigate the controlled tab itself outside the worker
    scope, replacing its history entry rather than forcing the waiting worker.
    No registration, cache, or save data is changed by this helper.
    """
    target = urljoin(url, '../probe.html')
    page.bring_to_front()
    with page.expect_navigation(url=target, wait_until='domcontentloaded'):
        page.evaluate("(url) => { setTimeout(() => location.replace(url), 25); }", target)
    assert page.url == target, page.url
    assert page.evaluate('navigator.serviceWorker.controller === null')
    return page
