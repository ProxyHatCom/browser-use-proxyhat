"""Tests for proxyhat_browser_session.

browser-use (and Playwright) are heavy optional dependencies, so instead of
installing them we inject a tiny fake ``browser_use`` module that records the
kwargs its ``BrowserSession`` receives. That verifies our wiring — proxy dict in,
extra kwargs forwarded — without any browser install or network.
"""

import sys
from types import ModuleType, SimpleNamespace

import pytest

from browser_use_proxyhat import proxyhat_browser_session


@pytest.fixture
def fake_browser_use(monkeypatch):
    captured = {}

    class BrowserSession:
        def __init__(self, **kwargs):
            captured.update(kwargs)
            self.kwargs = kwargs

    module = ModuleType("browser_use")
    module.BrowserSession = BrowserSession
    monkeypatch.setitem(sys.modules, "browser_use", module)
    return SimpleNamespace(captured=captured, cls=BrowserSession)


def test_applies_proxy_and_forwards_kwargs(fake_browser_use):
    session = proxyhat_browser_session(username="ph-1", password="pw", country="us", headless=True)
    assert isinstance(session, fake_browser_use.cls)
    proxy = fake_browser_use.captured["proxy"]
    assert proxy["server"] == "http://gate.proxyhat.com:8080"
    assert proxy["username"].startswith("ph-1-country-us")
    assert proxy["password"] == "pw"
    # Default sticky pins one IP for the whole agent session.
    assert "-sid-" in proxy["username"]
    # Extra browser kwargs pass through untouched.
    assert fake_browser_use.captured["headless"] is True


def test_rotating_option(fake_browser_use):
    proxyhat_browser_session(username="ph-1", password="pw", sticky=False)
    assert "-sid-" not in fake_browser_use.captured["proxy"]["username"]
