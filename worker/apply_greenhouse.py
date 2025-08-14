# worker/apply_greenhouse.py
from playwright.async_api import async_playwright

async def apply_greenhouse(job_url: str, profile: dict):
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=False)  
        ctx = await browser.new_context()
        page = await ctx.new_page()
        await page.goto(job_url, wait_until="domcontentloaded")

        async def try_fill(selector, value):
            el = await page.query_selector(selector)
            if el and value:
                await el.fill(value)

        await try_fill('input[name="first_name"]', profile.get("first_name"))
        await try_fill('input[name="last_name"]', profile.get("last_name"))
        await try_fill('input[type="email"]', profile.get("email"))
        await try_fill('input[type="tel"]', profile.get("phone"))


        btn = await page.query_selector('button[type="submit"], input[type="submit"]')
        if btn:
            await btn.click()

        await page.wait_for_timeout(2000)
        await browser.close()
    return "success"
