# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# Import Dataset
data = pd.read_csv('Bestsellers with categories.csv')
print(data.head())

print(data.isnull().sum())
variance_rating = np.var(data['User Rating'])
std_rating = np.std(data['User Rating'])

print("Variance of User Rating -", variance_rating)
print("Standard Deviation of User Rating -", std_rating)

variance_price = np.var(data['Price'])
std_price = np.std(data['Price'])

print("Variance of Price -", variance_price)
print("Standard Deviation of Price -", std_price)

plt.hist(data['User Rating'])
plt.xlabel("User Rating")
plt.ylabel("Count of Books")
plt.title("Distribution of User Rating")
plt.show()

bins_rating = np.arange(3.5, 5.1, 0.2)

plt.hist(data['User Rating'], bins=bins_rating, edgecolor='black', color='g')
plt.xlabel("User Rating")
plt.ylabel("Count of Books")
plt.title("Customized Histogram of User Rating")
plt.xticks(bins_rating)
plt.show()

plt.hist(data['Price'])
plt.xlabel("Price")
plt.ylabel("Count of Books")
plt.title("Distribution of Price")
plt.show()
bins_price = np.arange(0, 110, 10)

plt.hist(data['Price'], bins=bins_price, edgecolor='black', color='g')
plt.xlabel("Price")
plt.ylabel("Count of Books")
plt.title("Customized Histogram of Price")
plt.xticks(bins_price)
plt.show()
