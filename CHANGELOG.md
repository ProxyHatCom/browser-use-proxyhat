# Changelog

## [0.2.1] - 2026-12-19

### Changed
- Allow `proxyhat>=0.3.0,<0.6`. SDK 0.4 and 0.5 only add API, and the cap at `<0.4` blocked installing this package next to crawl4ai-proxyhat, scrapegraphai-proxyhat or nodriver-proxyhat 0.3, which need `proxyhat>=0.5`.
- README: the install line pins `browser-use<1.0`.

## [0.2.0] - 2026-12-16

- Requires `proxyhat>=0.3.0,<0.4`. The SDK now returns `socks5h://` for SOCKS5, so hostnames resolve at the gateway; auto-pick also skips `provisioning` sub-users.
### Fixed
- Cap `browser-use` at `<1.0`: browser-use 1.x removed `BrowserSession`/`BrowserProfile`/`ProxySettings` and has no local-browser proxy option (`Browser()` only offers `cloud_proxy_country_code`), so 0.1.1 raised `ImportError` there. README documents this.
- Sub-user auto-pick now requires `lifecycle_status == "active"`, skips `provisioning` and suspended sub-users, and treats a traffic limit as binding only when `is_traffic_limited` is set (`traffic_limit == 0` then means no traffic).
- `city` without `region` raises a clear `ValueError` instead of producing an unresolvable username.

### Added
- Tests against the real browser-use (skipped when not installed); compat workflow tests browser-use 0.x, watches 1.x and re-enables itself weekly (keepalive).
- `AGENTS.md`, "Parallel use" README section (one sid per worker), docs deep link, 195+ countries, fixed region/city example.
