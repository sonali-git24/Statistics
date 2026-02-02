# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# Import Dataset
data = pd.read_csv('Bestsellers with categories.csv')
print(data.head())
print(data.isnull().sum())
price_10_percentile = np.percentile(data['Price'], 10)
print("10% percentile value of Price -", price_10_percentile)
Q1_price = np.percentile(data['Price'], 25)
Q2_price = np.percentile(data['Price'], 50)   # Median
Q3_price = np.percentile(data['Price'], 75)

IQR_price = Q3_price - Q1_price

print("Q1 of Price -", Q1_price)
print("Q2 (Median) of Price -", Q2_price)
print("Q3 of Price -", Q3_price)
print("Inter Quartile Range (Price) -", IQR_price)
Q1_rating = np.percentile(data['User Rating'], 25)
Q2_rating = np.percentile(data['User Rating'], 50)   # Median
Q3_rating = np.percentile(data['User Rating'], 75)

IQR_rating = Q3_rating - Q1_rating

print("Q1 of User Rating -", Q1_rating)
print("Q2 (Median) of User Rating -", Q2_rating)
print("Q3 of User Rating -", Q3_rating)
print("Inter Quartile Range (User Rating) -", IQR_rating)

plt.boxplot(data['Price'])
plt.xlabel("Price")
plt.ylabel("Values")
plt.title("Boxplot of Price")
plt.show()

plt.boxplot(data['User Rating'])
plt.xlabel("User Rating")
plt.ylabel("Values")
plt.title("Boxplot of User Rating")
plt.show()

