
import pandas as pd

df = pd.read_csv('../data/retail_sales.csv')

df.dropna(inplace=True)
df = df[df['NumberOfItemsPurchased'] > 0]
df['TotalSales'] = df['NumberOfItemsPurchased'] * df['CostPerItem']
df['TransactionTime'] = pd.to_datetime(df['TransactionTime'])
df['Month'] = df['TransactionTime'].dt.month
df['Year'] = df['TransactionTime'].dt.year

df.to_csv('../data/cleaned_sales.csv', index=False)
