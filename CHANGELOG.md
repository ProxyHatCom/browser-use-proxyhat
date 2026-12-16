# Changelog

## [0.2.0] - 2026-12-16

- Pin `proxyhat>=0.2.0,<0.3`. Skipping `provisioning` sub-users in auto-pick takes effect only with `proxyhat>=0.3`; 0.2.x `SubUser` drops that field, so the check is a no-op there (suspended / non-active / traffic-limit filters work with 0.2.x).
### Fixed
- Cap `browser-use` at `<1.0`: browser-use 1.x removed `BrowserSession`/`BrowserProfile`/`ProxySettings` and has no local-browser proxy option (`Browser()` only offers `cloud_proxy_country_code`), so 0.1.1 raised `ImportError` there. README documents this.
- Sub-user auto-pick now requires `lifecycle_status == "active"`, skips `provisioning` and suspended sub-users, and treats a traffic limit as binding only when `is_traffic_limited` is set (`traffic_limit == 0` then means no traffic).
- `city` without `region` raises a clear `ValueError` instead of producing an unresolvable username.

### Added
- Tests against the real browser-use (skipped when not installed); compat workflow tests browser-use 0.x, watches 1.x and re-enables itself weekly (keepalive).
- `AGENTS.md`, "Parallel use" README section (one sid per worker), docs deep link, 195+ countries, fixed region/city example.
