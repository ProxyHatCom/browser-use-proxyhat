"""Runs against the REAL browser-use when it is installed (skipped otherwise).

The other session tests use a fake module; this one guards against upstream
renaming/removing the proxy surface (as browser-use 1.0 did) going unnoticed.
"""

import pytest

pytest.importorskip("browser_use")

from browser_use_proxyhat import proxyhat_browser_session  # noqa: E402


def test_real_browser_session_gets_proxy():
    session = proxyhat_browser_session(username="ph-1", password="pw", country="us", headless=True)
    proxy = session.browser_profile.proxy
    assert proxy.server == "http://gate.proxyhat.com:8080"
    assert proxy.username.startswith("ph-1-country-us")
    assert proxy.password == "pw"
