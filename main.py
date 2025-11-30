"""Cookie transfer utilities for httpx and playwright.

This module provides utilities to transfer cookies from httpx HTTP clients
to playwright browser contexts, enabling seamless session sharing between
HTTP requests and browser automation.
"""

from typing import Any
import httpx
from playwright.sync_api import Page


def extract_httpx_cookies(client: httpx.Client) -> httpx.Cookies:
    """Extract cookies from an httpx client.

    Args:
        client: An httpx.Client instance with cookies to extract.

    Returns:
        The cookies from the httpx client's cookie jar.
    """
    return client.cookies.jar


def transfer_cookies_to_playwright(
    page: Page, cookies: httpx.Cookies, domain: str | None = None
) -> None:
    """Transfer cookies from httpx to a playwright page context.

    Args:
        page: A playwright Page instance to receive the cookies.
        cookies: Cookies extracted from an httpx client.
        domain: Optional domain filter (currently unused, kept for API compatibility).

    Example:
        >>> import httpx
        >>> from playwright.sync_api import sync_playwright
        >>>
        >>> # Make authenticated requests with httpx
        >>> client = httpx.Client()
        >>> client.get("https://example.com/login", ...)
        >>>
        >>> # Transfer cookies to playwright
        >>> with sync_playwright() as p:
        >>>     browser = p.chromium.launch()
        >>>     page = browser.new_page()
        >>>     cookies = extract_httpx_cookies(client)
        >>>     transfer_cookies_to_playwright(page, cookies)
        >>>     # Now the page has the same cookies as httpx client
        >>>     page.goto("https://example.com/dashboard")
    """
    playwright_cookies: list[dict[str, Any]] = []

    for cookie in cookies:
        playwright_cookies.append(
            {
                "name": cookie.name,
                "value": cookie.value,
                "domain": cookie.domain,
                "path": cookie.path,
                "expires": cookie.expires if cookie.expires else -1,
                "secure": cookie.secure,
            }
        )

    page.context.add_cookies(playwright_cookies)
