# Cookie Transfer

Transfer cookies from httpx HTTP clients to playwright browser contexts.

## Overview

This utility enables seamless session sharing between httpx HTTP requests and playwright browser automation. Use it when you need to authenticate with httpx and then continue the session in a browser context.

## Installation

```bash
pip install httpx playwright
```

## Usage

```python
import httpx
from playwright.sync_api import sync_playwright
from main import extract_httpx_cookies, transfer_cookies_to_playwright

# Authenticate using httpx
client = httpx.Client()
response = client.post("https://example.com/login", data={
    "username": "user",
    "password": "pass"
})

# Extract cookies from httpx client
cookies = extract_httpx_cookies(client)

# Transfer cookies to playwright
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    # Transfer the cookies
    transfer_cookies_to_playwright(page, cookies)

    # Now the playwright page has the same session
    page.goto("https://example.com/dashboard")

    # Continue with browser automation...
    browser.close()
```

## API Reference

### `extract_httpx_cookies(client: httpx.Client) -> httpx.Cookies`

Extracts cookies from an httpx client's cookie jar.

**Parameters:**
- `client`: An httpx.Client instance with cookies to extract

**Returns:**
- The cookies from the httpx client's cookie jar

### `transfer_cookies_to_playwright(page: Page, cookies: httpx.Cookies, domain: str | None = None) -> None`

Transfers cookies from httpx to a playwright page context.

**Parameters:**
- `page`: A playwright Page instance to receive the cookies
- `cookies`: Cookies extracted from an httpx client
- `domain`: Optional domain filter (currently unused)

## Use Cases

- **Session Persistence**: Authenticate via API and continue in browser
- **Hybrid Workflows**: Mix HTTP requests with browser automation
- **Testing**: Set up authenticated sessions quickly for E2E tests

## Requirements

- Python 3.10+
- httpx
- playwright

## License

MIT
