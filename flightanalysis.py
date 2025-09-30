import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('airlines_flights_data.csv')
print(data.head())

#remove índex column

data.drop( columns = 'index', inplace = True)
print(data.head())
print(data.info())
print(data.describe())
max_dur = data[ data['duration'] == 49.830000]
print(max_dur)
print(data [ data['price'] == 123071.000000])
print(data.isnull().sum())
print(data['airline'].nunique())
print(data['airline'].value_counts(ascending=True).plot.barh(color = ['lightgreen', 'lightblue']))
plt.title('Number of flights by Airline')
plt.xlabel('Number of Flights')
plt.ylabel('Airline')
#plt.show()

x = data['departure_time'].value_counts()
y = data['arrival_time'].value_counts()
plt.figure(figsize = (16,4))
plt.subplot(1,2,1)
plt.bar(x.index, y.values)
#plt.show()

print(data.head())
source_count = data['source_city'].value_counts()
dest_count = data['destination_city'].value_counts()
print(source_count.index)
print(dest_count.values)
plt.figure(figsize = (16,4))
plt.subplot(1,2,1)
plt.barh(source_count.index, source_count.values, color = ['lightgreen', 'lightblue'])
plt.title('Number of flights by Source city')
plt.xlabel('Number of Flights')
plt.ylabel('Cities')

plt.subplot(1,2,2)
plt.barh(dest_count.index, dest_count.values, color= ['orange', 'pink'])
plt.title('Number of flights by Destination city')
plt.xlabel('Number of Flights')
plt.ylabel('Cities')
plt.show()

meanticket = data.groupby('airline')['price'].mean()
sns.catplot(x = 'airline', y = 'price', kind = 'bar', palette = 'rocket', data = data, hue = 'class')

plt.show()

departtime = data.groupby('departure_time')['price'].mean()
arrivetime = data.groupby('arrival_time')['price'].mean()
sns.catplot(x = 'departure_time', y = 'price', kind = 'bar', palette = 'mako', data = data)
plt.show()

sns.relplot(x = 'destination_city', y = 'price', data = data, col = 'source_city', kind = 'line') 
plt.show()

data['days_left'].nunique()
data['days_left'].unique()

daysleft_price = data.groupby('days_left')['price'].mean() 
print(daysleft_price)
sns.relplot(y='price', x = 'days_left', kind='line', data = data)
plt.show()











