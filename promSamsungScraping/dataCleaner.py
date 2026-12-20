import pandas as pd

def dataCleaner(data):
    df = pd.DataFrame(data)
    df.drop_duplicates().fillna(' ')
    link = df['Link'].str.contains('https://prom.ua/ua/Samsung-galaxy-2.html')
    df = df[~link]
    df.to_csv('phones.csv', index=False)
