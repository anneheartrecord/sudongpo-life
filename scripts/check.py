"""Open index.html in headless Chromium and check it.

    python3 scripts/check.py           # checks only
    python3 scripts/check.py --shots   # also refresh the README screenshots in docs/images/

Checks, for desktop and phone widths in both languages: no page errors and no
horizontal overflow. Needs Python Playwright (pip install playwright, then
playwright install chromium).
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

root = pathlib.Path(__file__).resolve().parent.parent
url = (root / 'index.html').as_uri()
img = root / 'docs/images'
shots = '--shots' in sys.argv
HUANGZHOU = 13  # index of the 黄州 station in data/facts.json


async def open_page(browser, viewport, scheme, lang, errors):
    ctx = await browser.new_context(viewport=viewport, color_scheme=scheme, device_scale_factor=2)
    page = await ctx.new_page()
    page.on('pageerror', lambda e: errors.append(f'{viewport["width"]}px {lang}: {e}'))
    await page.goto(url)
    await page.evaluate('document.fonts.ready')
    await page.click(f'#lang-{lang}')
    await page.wait_for_timeout(500)
    return ctx, page


async def overflow(page):
    return await page.evaluate('document.documentElement.scrollWidth - innerWidth')


async def main():
    errors, report = [], []
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for viewport, scheme in (({'width': 1400, 'height': 900}, 'light'), ({'width': 390, 'height': 844}, 'dark')):
            for lang in ('zh', 'en'):
                ctx, page = await open_page(browser, viewport, scheme, lang, errors)
                ov = await overflow(page)
                report.append(f'{viewport["width"]}px {lang}: overflow={ov}')
                if ov > 0:
                    errors.append(f'{viewport["width"]}px {lang}: horizontal overflow {ov}px')
                if shots and lang == 'zh':
                    if viewport['width'] > 500:
                        await page.screenshot(path=str(img / 'hero.png'))
                        for _ in range(HUANGZHOU):
                            await page.click('#next')
                        await page.wait_for_timeout(1600)
                        bar = await page.add_style_tag(content='.bar{visibility:hidden}')  # sticky header would cover the element
                        await page.locator('.atlas').screenshot(path=str(img / 'route.png'))
                        await bar.evaluate('e => e.remove()')
                        for name in ('curve', 'huangzhou'):
                            await page.evaluate(f'document.getElementById("{name}").scrollIntoView()')
                            await page.wait_for_timeout(600)
                            await page.screenshot(path=str(img / f'{name}.png'))
                    else:
                        await page.screenshot(path=str(img / 'phone.png'))
                await ctx.close()
        await browser.close()
    print('\n'.join(report))
    if errors:
        print('FAIL\n' + '\n'.join(errors))
        sys.exit(1)
    print('OK')


asyncio.run(main())
