
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../data/cleaned_sales.csv')

monthly_sales = df.groupby('Month')['TotalSales'].sum()

monthly_sales.plot(kind='line')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.show()
