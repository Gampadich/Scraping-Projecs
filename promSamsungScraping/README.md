# Prom.ua Product Scraper

A Python-based web scraping tool designed to collect smartphone product listings from Prom.ua using Playwright. The scraper extracts product information from paginated search results, processes the collected data with Pandas, and exports it to a CSV file.

## Features

- **Product Scraping** — extract smartphone listings from Prom.ua search results.
- **Pagination Support** — automatically navigate through multiple pages of search results.
- **Product Information Extraction** — collect product titles, links, prices, availability, ratings, installment prices, and seller information.
- **Data Cleaning** — process scraped records using Pandas and filter out unwanted entries.
- **Duplicate Handling** — remove duplicate product records.
- **CSV Export** — save the collected data to `phones.csv` with UTF-8 encoding.
- **Incremental Data Export** — update the CSV file after processing each page.

## Technologies Used

- **Python** — core programming language.
- **Playwright** — browser automation and web scraping.
- **Pandas** — data processing and CSV export.

## Project Structure

```text
PromScraper/
├── scraper.py       # Main scraping logic
├── dataCleaner.py   # Data processing and CSV export
└── phones.csv       # Exported product data
```

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd PromScraper
```

2. Install dependencies:

```bash
pip install playwright pandas
```

3. Install Playwright browsers:

```bash
playwright install chromium
```

## Usage

Run the scraper:

```bash
python scraper.py
```

The script opens a Chromium browser, collects product information from Prom.ua search results, navigates through available pages, and saves the processed data to `phones.csv`.

## Output Data

The exported CSV file contains the following fields:

| Field | Description |
|---|---|
| Link | Product page URL |
| Title | Product name |
| Availability | Product availability status |
| Rating | Product rating |
| Loan | Installment payment information |
| Company | Seller name |
| Company Rating | Seller rating |
| Old Price | Previous price, if available |
| Price | Current product price |

## Notes

- The scraper is currently configured to collect Samsung Galaxy A57 search results.
- Product data is extracted from the page structure using CSS selectors.
- Website layout changes may require updating the selectors.
- The browser runs in visible mode (`headless=False`) for easier inspection and debugging.

## Disclaimer

This project was created for educational and portfolio purposes. Please respect Prom.ua's terms of service, robots.txt directives, and applicable website usage policies when scraping data.