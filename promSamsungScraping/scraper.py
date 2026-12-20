from playwright.sync_api import sync_playwright
from dataCleaner import dataCleaner

# Accumulates scraped product records across all paginated search results.
data = []

# Start Playwright and launch a visible Chromium window for debugging/inspection.
p = sync_playwright().start()
browser = p.chromium.launch(headless=False)
page = browser.new_page()

# Open the Prom.ua search results page filtered to the Samsung Galaxy A57 category.
page.goto("https://prom.ua/ua/search?search_term=samsung%20galaxy%20a%2057&category=5090301")

while True:
    # Select all product cards inside the results grid.
    phones = page.query_selector_all('.jEOvI > .VVEz-')

    for phone in phones:
        # Extract primary link and title from the main anchor element.
        linkElem = phone.query_selector('a')
        link = linkElem.get_attribute('href')
        title = linkElem.get_attribute('title')

        # Extract optional card metadata, defaulting to empty strings when absent.
        availabilityElem = phone.query_selector('div[class="CYbEu SO5P- Aena- kr6VE wn21Y"] > span')
        availability = availabilityElem.inner_text() if availabilityElem else ''

        ratingElem = phone.query_selector('span[class="la9uy R-q6-"]')
        rating = ratingElem.inner_text() if ratingElem else ''

        loanElem = phone.query_selector('span[data-qaid="product_pay_parts_price_text"]')
        loan = loanElem.inner_text() if loanElem else ''

        companyElem = phone.query_selector('span[data-qaid="company_name"]')
        company = companyElem.inner_text() if companyElem else ''

        companyRatingElem = phone.query_selector('span[class="se07P aV5Sw iuo87 poBhl"]')
        companyRating = companyRatingElem.inner_text() if companyRatingElem else ''

        # Keep an explicit placeholder when no discount price is rendered.
        oldPriceElem = phone.query_selector('span[data-qaid="old_price"]')
        oldPrice = oldPriceElem.inner_text() if oldPriceElem else "Haven't discount yet"

        priceElem = phone.query_selector('div[data-qaid="product_price"]')
        price = priceElem.inner_text() if priceElem else ''

        # Normalize relative URLs before appending the record.
        data.append({
            'Link': 'https://prom.ua' + str(link),
            'Title': title,
            'Availability': availability,
            'Rating': rating,
            'Loan': loan,
            'Company': company,
            'Company Rating': companyRating,
            'Old Price': oldPrice,
            'Price': price
        })

    try:
        # Advance to the next page; exit the loop once pagination ends.
        nextPageButton = page.locator('a[data-qaid="next_page"]')
        nextPageButton.click()
    except Exception:
        break
    finally:
        # Log raw progress and persist a cleaned CSV snapshot after each page.
        print(data)
        dataCleaner(data)

# Brief pause before tearing down the browser session.
page.wait_for_timeout(2000)
browser.close()
p.stop()