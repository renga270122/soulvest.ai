"""Check the SoulSkill listing on desktop and phone; STAGED_HUB_DIR previews edited files."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

URL = os.environ.get('HUB_TEST_URL', 'https://soulvest.ai/')
APP = 'https://skill.soulvest.ai/'
staged = os.environ.get('STAGED_HUB_DIR')
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    for width, height in [(1280, 900), (390, 844)]:
        context = browser.new_context(viewport={'width': width, 'height': height})
        page = context.new_page()
        if staged:
            page.route(URL, lambda route: route.fulfill(path=str(Path(staged) / 'index.html'), content_type='text/html'))
            page.route(URL + 'hub.css', lambda route: route.fulfill(path=str(Path(staged) / 'hub.css'), content_type='text/css'))
        page.goto(URL, wait_until='networkidle')
        card = page.locator('#products .skill-card')
        expect(card.get_by_role('heading', name='SoulSkill', exact=True)).to_be_visible()
        expect(card).to_contain_text('ATS compatibility and job eligibility scores')
        expect(card).to_contain_text('Matched and missing keywords')
        expect(card).to_contain_text('not a guarantee of shortlisting')
        expect(page.locator('#products .product-card')).to_have_count(3)
        link = card.get_by_role('link', name='Explore SoulSkill')
        expect(link).to_have_attribute('href', APP)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'Horizontal overflow'
        card.scroll_into_view_if_needed()
        page.screenshot(path=f'/tmp/soulskill-listing-{width}.png', full_page=False)
        link.click()
        page.wait_for_url(APP + '**')
        expect(page.get_by_role('heading', name='Your experience. Its full potential.')).to_be_visible()
        print(f'PASS {width}px: three products, SoulSkill copy, no overflow, app navigation')
        context.close()
    browser.close()
