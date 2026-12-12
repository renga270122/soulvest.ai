import asyncio, os
from pathlib import Path
from playwright.async_api import async_playwright, expect

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for width,height in [(1280,1800),(390,844)]:
            page=await browser.new_page(viewport={'width':width,'height':height})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            try:
                await page.goto(os.environ.get('HUB_TEST_URL','http://localhost:8091/'),wait_until='domcontentloaded')
                await expect(page.get_by_role('heading',name='Thoughtful tools. Meaningful moments.',exact=True)).to_be_visible()
                await expect(page.get_by_role('link',name='Create a free card',exact=True)).to_have_attribute('href','https://card.soulvest.ai/')
                await expect(page.locator('a[href*="streamlit.app"]')).to_have_count(0)
                await expect(page.locator('#quiz-modal, #dashboard, #newsletter')).to_have_count(0)
                assert await page.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'Horizontal overflow'
                await page.screenshot(path=f'/tmp/browser/soulvest-hub/{width}.png')
                await page.get_by_role('link',name='Our products',exact=True).click()
                await expect(page.get_by_role('heading',name='Soulvest Card',exact=True)).to_be_visible()
                await page.get_by_role('link',name='Create your free card',exact=True).scroll_into_view_if_needed()
                await expect(page.get_by_role('link',name='Create your free card',exact=True)).to_have_attribute('href','https://card.soulvest.ai/')
                agency=page.get_by_role('article').filter(has=page.get_by_role('heading',name='Soulvest Media',exact=True))
                await expect(agency.get_by_role('link',name='Explore Soulvest Media',exact=True)).to_have_attribute('href','https://www.soulvestmedia.com/')
                await expect(agency.get_by_role('link',name='Chat on WhatsApp',exact=True)).to_have_attribute('href','https://wa.me/918073887917?text=Hi%20Soulvest%20Media%2C%20I%E2%80%99d%20like%20to%20grow%20my%20business.')
                await agency.scroll_into_view_if_needed()
                await page.screenshot(path=f'/tmp/browser/soulvest-hub/agency-{width}.png')
                await page.locator('summary').filter(has_text='Which languages can I use?').click()
                await expect(page.get_by_text('English, Tamil, Kannada, Hindi, Telugu and Malayalam.',exact=False).filter(visible=True)).to_be_visible()
                await page.get_by_role('link',name='More about Soulvest',exact=True).click()
                await expect(page.get_by_role('heading',name='About Soulvest.ai',exact=True)).to_be_visible()
                await expect(page.get_by_text('Soulvest Card for free birthday, anniversary and Indian-festival greeting cards.',exact=True)).to_be_visible()
                await page.goto(os.environ.get('HUB_TEST_URL','http://localhost:8091/').rstrip('/')+'/contact.html',wait_until='domcontentloaded')
                await expect(page.get_by_role('heading',name='Contact Soulvest.ai',exact=True)).to_be_visible()
                await expect(page.locator('a[href*="linkedin.com"]')).to_have_count(0)
                assert not errors, errors
                print(f'PASS {width}: homepage, product links, FAQ, supporting page, no overflow or runtime errors')
            except Exception:
                print(await page.locator('body').aria_snapshot())
                await page.screenshot(path='/tmp/browser/soulvest-hub/failure.png')
                raise
            await page.close()
        await browser.close()
asyncio.run(main())
