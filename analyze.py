import pandas as pd
import csv
import matplotlib.pylab as plt
import seaborn as sns
from datasets import load_dataset



df = pd.read_csv('healthcare.csv')
print(df.head())
gender_female = df[df['Gender'].str.contains('Female')].head()


df.sort_values(by='Discharge Date',  inplace=True)
print(df.head(10))
print(df.info())
print(df.describe())
print(df[['Age', 'Billing Amount']].iloc[0:5])
print(df[df.Gender == 'Male'].head(3))

print(df.head(10))
print(df.info())
print(df.describe())

abnormal_test = df[(df['Test Results'] == 'Abnormal') & (df['Gender'] == 'Male')]
print(abnormal_test)












