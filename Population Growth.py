#In this Project, you have to find out the top 10 countries with the biggest population growth for the year 1952 - 2007 using Bar Plot.
import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv('Countries Data.csv')
data['population_growth'] = data.groupby('country')['population'].diff()
top_10_countries = data.groupby('country')['population_growth'].max().nlargest(10)
plt.figure(figsize=(10, 6))
top_10_countries.plot(kind='bar')
plt.title('Top 10 Countries with the Biggest Population Growth (1952-2007)')
plt.xlabel('Country')
plt.ylabel('Population Growth')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()