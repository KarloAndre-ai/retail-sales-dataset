#my imports

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


#reading the csv file
df = pd.read_csv('data/retail_sales_dataset.csv')


#printing the dataset
print(df.head())

#displaying the shape of the dataset 
print("shape of the dataset:", df.shape)

#displaying the column information of the dataset
print("column information of the dataset:", df.info())

#finding out if there is any null values in the dataset
print("null values in the dataset:", df.isnull().sum())

#checking for duplicate records in the dataset
print("duplicate records in the dataset:", df.duplicated().sum())


#convert date to datetime formet
df['Date'] = pd.to_datetime(df["Date"], format='%Y-%m-%d')


#question 1: revenue by product category
revenue_by_category = df.groupby('Product Category')['Total Amount'].sum().sort_values(ascending=False)
print("Revenue by Product Category: \n", revenue_by_category)

#question 2: units sold by product category
units_sold_by_category = df.groupby('Product Category')['Quantity'].sum().sort_values(ascending=False)
print("Units sold by Product Category: \n", units_sold_by_category)

#question 3: which product category has the most transactions?
most_transactions_category = df['Product Category'].value_counts().idxmax()
print("product category with the most transactions:", most_transactions_category)

#question 4: which month had the highest revenue?
highest_month = df.groupby(df['Date'].dt.to_period('M'))['Total Amount'].sum()
highest_month_revenue = highest_month.idxmax()
following_months = df.groupby(df['Date'].dt.to_period('M'))['Total Amount'].sum().sort_values(ascending=False).head(5)
print("month with the highest revenue:", highest_month_revenue)
print("following months with highest revenue: \n", following_months)

#question 5: what is the average order value?
avg_order = df['Total Amount'].mean()
print("average order value:", avg_order)

#question 6: which category has the highest average price?
avg_price_per_category = df.groupby('Product Category')['Price per Unit'].mean().sort_values(ascending=False)
print("category with the highest average price: \n", avg_price_per_category)

#question 7 are there sales patterns by day of the week?
day_of_week_sales = df.groupby(df['Date'].dt.day_name())['Total Amount'].sum().sort_values(ascending=False)
print("sales patterns by day of the week: \n", day_of_week_sales)

#question 8: which category sells often but does not make the most revenue?
category_performance = df.groupby('Product Category').agg({
    'Transaction ID': 'nunique',
    'Quantity': 'sum',
    'Total Amount': 'sum'
})

print("category performance: \n", category_performance)

#Question 9: which category has fewer transactions but higher revenue?
category_performance['Revenue per Transaction'] = category_performance['Total Amount'] / category_performance['Transaction ID']
print("category performance with revenue per transaction: \n", category_performance)

#question 10: how does revenue compare across categories visually?
plt.bar(revenue_by_category.index, revenue_by_category.values)
plt.title('Revenue by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Revenue')
plt.show()

#question 11: how do monthly sales trends look over time?
plt.figure(figsize=(10, 6))
plt.plot(highest_month.index.astype(str), highest_month.values)
plt.title('Monthly Sales Trend Over Time')
plt.xlabel('Months')
plt.ylabel('Revenue')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig('monthly_sales_trend.png', dpi=300)
plt.close()

#question 12: what does the relationship between quantity sold and revenue look like?
plt.figure(figsize=(10, 6))

plt.scatter(df['Quantity'], df['Total Amount'])

plt.title('Quantity Sold vs. Revenue')
plt.xlabel('Quantity Sold')
plt.ylabel('Revenue')

plt.grid(True)
plt.tight_layout()
plt.savefig('quantity_vs_revenue.png', dpi=300)
plt.close()
