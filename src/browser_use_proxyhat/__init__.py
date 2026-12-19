"""browser-use-proxyhat — route browser-use agents through ProxyHat residential proxies."""

from browser_use_proxyhat._resolve import ProxyHatConfigError, resolve_credentials
from browser_use_proxyhat.proxy import proxyhat_browser_session, proxyhat_proxy

__all__ = [
    "ProxyHatConfigError",
    "proxyhat_browser_session",
    "proxyhat_proxy",
    "resolve_credentials",
]
__version__ = "0.2.1"
