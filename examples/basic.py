"""Minimal browser-use + ProxyHat example.

    PROXYHAT_API_KEY=ph_xxx OPENAI_API_KEY=sk_xxx python examples/basic.py

The agent runs entirely through a US residential IP, pinned for the whole session
(sticky by default) so cookies and fingerprint stay consistent across its steps.
"""

import asyncio

from browser_use import Agent, ChatOpenAI

from browser_use_proxyhat import proxyhat_browser_session


async def main() -> None:
    browser_session = proxyhat_browser_session(
        # api_key defaults to PROXYHAT_API_KEY; auto-selects an active sub-user.
        country="us",
        headless=False,
    )

    agent = Agent(
        task="Go to https://httpbin.org/ip and report the IP address you see.",
        llm=ChatOpenAI(model="gpt-4o-mini"),
        browser_session=browser_session,
    )
    await agent.run()


if __name__ == "__main__":
    asyncio.run(main())
