"""Build a browser-use proxy from ProxyHat residential gateway credentials.

browser-use 0.x accepts a Playwright-style proxy on its ``BrowserSession`` /
``BrowserProfile`` via the ``proxy=`` parameter (browser-use 1.x removed those classes
and has no local-browser proxy option yet, so this package supports ``browser-use<1.0``). The mapping has
``server`` / ``username`` / ``password``. ``proxyhat_proxy`` returns exactly that
mapping; ``proxyhat_browser_session`` wires it straight into a ``BrowserSession``.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from proxyhat import (
    PROXYHAT_GATEWAY,
    PROXYHAT_PORT_HTTP,
    PROXYHAT_PORT_SOCKS5,
    build_proxy_username,
)

from browser_use_proxyhat._resolve import resolve_credentials

if TYPE_CHECKING:
    from browser_use import BrowserSession

# Sensible default for a browser agent: pin one residential IP for the whole
# session so cookies and fingerprint stay consistent across the agent's steps.
DEFAULT_STICKY = "30m"


def proxyhat_proxy(
    *,
    api_key: str | None = None,
    username: str | None = None,
    password: str | None = None,
    sub_user: str | None = None,
    country: str | None = None,
    region: str | None = None,
    city: str | None = None,
    sticky: bool | str | None = DEFAULT_STICKY,
    filter: str | None = None,
    protocol: str = "http",
) -> dict[str, str]:
    """Return a browser-use / Playwright proxy dict for the ProxyHat gateway.

    The returned mapping is ``{"server", "username", "password"}`` where
    ``server`` is ``http://gate.proxyhat.com:8080`` (or ``socks5://…:1080``),
    ``username`` is the SDK-built targeting username, and ``password`` is the
    sub-user gateway password. Hand it to ``proxy=`` on a ``Browser`` /
    ``BrowserSession`` / ``BrowserProfile``.

    Sticky vs rotating:

    - ``sticky="30m"`` (default) or ``sticky=True`` pins one residential IP for
      the session — recommended for browser agents.
    - ``sticky=False`` (or ``None``) rotates: a fresh residential IP per connection.
    - ``sticky="2h"`` sets a custom session lifetime.

    Geo/quality targeting: ``country`` (ISO code or ``"any"``), ``region``,
    ``city``, ``filter`` (AI IP-quality tier).
    """
    if city and not region:
        raise ValueError(
            "browser-use-proxyhat: `city` requires `region` (e.g. region='california', city='los_angeles'); "
            "the gateway cannot resolve a city on its own."
        )
    user, pw = resolve_credentials(
        api_key=api_key,
        username=username,
        password=password,
        sub_user=sub_user,
    )
    gateway_username = build_proxy_username(
        user,
        country=country,
        region=region,
        city=city,
        sticky=sticky,
        filter=filter,
    )
    port = PROXYHAT_PORT_SOCKS5 if protocol == "socks5" else PROXYHAT_PORT_HTTP
    return {
        "server": f"{protocol}://{PROXYHAT_GATEWAY}:{port}",
        "username": gateway_username,
        "password": pw,
    }


def proxyhat_browser_session(
    *,
    api_key: str | None = None,
    username: str | None = None,
    password: str | None = None,
    sub_user: str | None = None,
    country: str | None = None,
    region: str | None = None,
    city: str | None = None,
    sticky: bool | str | None = DEFAULT_STICKY,
    filter: str | None = None,
    protocol: str = "http",
    **browser_kwargs: Any,
) -> BrowserSession:
    """Return a browser-use ``BrowserSession`` with the ProxyHat proxy applied.

    Pass the result to ``Agent(browser_session=...)``. Any extra keyword
    arguments (``headless``, ``user_data_dir``, ``cdp_url``, …) are forwarded to
    ``BrowserSession`` unchanged. Sticky by default (one pinned IP for the whole
    agent session); pass ``sticky=False`` for a rotating IP.
    """
    proxy = proxyhat_proxy(
        api_key=api_key,
        username=username,
        password=password,
        sub_user=sub_user,
        country=country,
        region=region,
        city=city,
        sticky=sticky,
        filter=filter,
        protocol=protocol,
    )
    # Imported lazily: browser-use is an optional (peer) dependency so importing
    # this module never forces a Playwright install.
    from browser_use import BrowserSession

    return BrowserSession(proxy=proxy, **browser_kwargs)
