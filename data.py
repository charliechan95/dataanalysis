import pandas as pd
import csv
import matplotlib.pylab as plt
import seaborn as sns
from datasets import load_dataset
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import plotly.express as px
import dash
import dash_core_components as dcc
import dash_html_components as html

series = pd.Series([4,5,2,53,6,4])

data = {'Name': ['Jacob', 'Emily', 'Michael', 'Sarah', 'Peter'], 'Age': [25, 30, 35, 40, 54],
        'City': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Boston'],
        'Salary': [50000, 60000, 70000, 80000, 46000], 'Department': ['IT', 'HR', 'Finance', 'Marketing', 'Sales']}
df = pd.DataFrame(data)
data2 = {'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'], 'Age': [28, 32, 45, 23, 36], 
         'City': ['Seattle', 'San Francisco', 'Austin', 'Denver', 'Miami'], 'Salary': [75000, 85000, 95000, 65000, 72000],
         'Department': ['Engineering', 'Design', 'Product', 'Support', 'Operations']}
df2 = pd.DataFrame(data2)

outer_join = pd.merge(df, df2, how='outer', suffixes=('_left', '_right'))
print(outer_join)



print(df.head(2))
ages = df['Age']
name = df['Name']

filtered = df[df['Age'] > 30]
print(filtered)
df['Experience'] = [2, 5, 10, 15, 20]
df['JoinDate'] = pd.to_datetime(['2018-01-01', '2016-05-15', '2010-09-23', '2005-11-30', '2000-07-19'])


print(df)
df['Salary'] = df['Salary'].astype(float)
print(df.dtypes)
df_rename = df.rename(columns={'Name': 'Full Name', 'City': 'Location'}, inplace=True)

df_sorted = df.sort_values(['Salary'], inplace=True)
df_sortexperience = df.sort_values(['Experience'], inplace=True)
print(df.describe())


print(df['Salary'].mean())
plotline = df.plot(x='Experience', y='Salary', kind='scatter')


df['Salary'] = df['Salary'].apply(lambda x: x * 2)
grouped = df.groupby('Experience')
print(grouped['Salary'].mean())
print(df.head())
df.to_csv('people.csv', index=False)

def custom_agg(x):
    return x.max()
group = df.groupby('Department')['Salary'].agg(custom_agg)
print(group)

figure = px.line(df, x='Experience', y='Salary', title='Experience vs Salary')
#figure.show()
app = dash.Dash(__name__)
app.layout = html.Div([dcc.Graph(figure=figure)])

print(outer_join.isnull().sum())
print(outer_join.dtypes)
print(df['Salary'].value_counts())

