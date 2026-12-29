# Xi Universe 1.35.9 access hotfix

Production 1.35.8 could hold every launch behind Service Worker readiness, and its atomic install included the 66 MiB portable ZIP. The hotfix keeps online launch enabled, moves the portable ZIP to explicit download (then available in cache), bounds status RPC waits, and serves hash-verified online resources only when no complete installed game is available. The old complete-cache update/rollback logic, game contents and save keys remain unchanged. Existing workers still use natural activation; close all Xi windows to allow the new worker to take control, never clear site data.

Regression: browser with blocked workers; ten desktop catalog links and mobile PARADOX; missing ZIP during new registration; verified online resource; real offline shell; uncached game rejected offline. Existing offline migration and game acceptance remain mandatory.
