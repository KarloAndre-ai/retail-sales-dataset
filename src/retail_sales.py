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