import pandas as pd


def dataCleaner(data):
    """Normalize scraped listings into a DataFrame, filter junk rows, and export CSV."""
    # Convert the list of dicts into a tabular structure.
    df = pd.DataFrame(data)

    # Note: drop_duplicates() and fillna() return new DataFrames unless reassigned or inplace=True.
    df.drop_duplicates().fillna(' ')

    # Exclude known broken/placeholder promo URLs from the final dataset.
    link = df['Link'].str.contains('https://prom.ua/ua/Samsung-galaxy-2.html')
    df = df[~link]

    # Export without row indices and keep UTF-8 encoding for Cyrillic text.
    df.to_csv('phones.csv', index=False)