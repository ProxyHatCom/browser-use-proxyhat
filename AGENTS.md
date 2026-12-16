# AGENTS.md — browser-use-proxyhat

Routes browser-use agents through ProxyHat residential proxies: `proxyhat_proxy(...)` returns a Playwright-style `{server, username, password}` dict; `proxyhat_browser_session(...)` builds a `BrowserSession(proxy=...)`.

- Install: `pip install browser-use-proxyhat "browser-use<1.0"` (browser-use 1.x has no local proxy support yet — do not upgrade).
- Env vars: `PROXYHAT_API_KEY` (auto-picks an active sub-user), `PROXYHAT_SUBUSER`, or `PROXYHAT_USERNAME` + `PROXYHAT_PASSWORD`.
- Gateway: `gate.proxyhat.com`, HTTP `8080`, SOCKS5 `1080` (use socks5h:// where the client supports it (Chromium/Playwright/Puppeteer don't — use http://)). Targeting lives in the username (`-country-us-region-R-city-C-sid-<hex>-ttl-30m`).

Traps:
- `city` is only valid together with `region` (e.g. `region="california", city="los_angeles"`); the package raises `ValueError` otherwise.
- Sticky by default: one sid per worker / parallel agent. One sid saturates at ~4-5 parallel tunnels. Use `sticky=False` to rotate for search/scraping at volume.
- Traffic is decimal: 1 GB = 10^9 bytes (not 1024^3).
- A sub-user with `traffic_limit == 0` and `is_traffic_limited` true has no traffic; only `lifecycle_status == "active"` authenticates.

Tests: `pip install -e ".[dev,browser-use]" && pytest` (real-browser-use test skips if not installed). Lint: `ruff check .`

Docs: https://docs.proxyhat.com/connecting
