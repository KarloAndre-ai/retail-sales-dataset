#my imports

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


#reading the csv file
df = pd.read_csv('data/retail_sales_dataset.csv')

print(df.describe())
print(df.info())


#finding the category that made the most revenue
print()

#finding what are all in Product Category.
print(df['Product Category'].value_counts()) 

most_rev = df.groupby('Product Category').agg(
    transactions = ('Transaction ID', 'count'),
    quantity_sold = ('Quantity', 'sum'),
    avg_price = ('Price per Unit', 'mean'),
    total_rev = ('Total Amount', 'sum')
).sort_values(by = 'total_rev', ascending=False)

print(most_rev) #indicates electronics was the category with most revenue.