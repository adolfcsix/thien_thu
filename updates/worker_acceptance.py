"""Wait for the browser's actual service-worker state during release acceptance."""
from time import monotonic

from playwright.sync_api import Error


def wait_for_worker(page, expression, *, arg=None, timeout=60_000):
    deadline = monotonic() + timeout / 1000
    while monotonic() < deadline:
        if page.evaluate(expression, arg):
            return
        page.wait_for_timeout(250)
    raise AssertionError(f'Service worker did not reach the expected state: {expression}')


def acquire_first_worker(page, url, timeout=90_000):
    """Keep the initial client open and re-navigate only after registration is active."""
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
                return
            if state['active'] and monotonic() >= next_navigation:
                page.goto(url, wait_until='domcontentloaded')
                next_navigation = monotonic() + 5
        except Error as exc:
            if 'Execution context was destroyed' not in str(exc):
                raise
        page.wait_for_timeout(250)
    raise AssertionError(f'No controlling service worker for {url}: {state}')
