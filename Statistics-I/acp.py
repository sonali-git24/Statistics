# Import Libraries
import pandas as pd
import numpy as np
import statistics as stats
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv('Bestsellers with categories.csv')
print(data.head())
# Quantitative Features
quantitative_features = data.select_dtypes(include=['int64', 'float64']).columns
print("Quantitative Features:\n", quantitative_features)

# Categorical Features
categorical_features = data.select_dtypes(include=['object']).columns
print("\nCategorical Features:\n", categorical_features)
print("Null values in dataset:\n")
print(data.isnull().sum())
mean_rating = np.mean(data['User Rating'])
median_rating = np.median(data['User Rating'])
mode_rating = stats.mode(data['User Rating'])

print("Mean User Rating -", mean_rating)
print("Median User Rating -", median_rating)
print("Mode User Rating -", mode_rating)

mean_price = np.mean(data['Price'])
median_price = np.median(data['Price'])
mode_price = stats.mode(data['Price'])

print("Mean Price -", mean_price)
print("Median Price -", median_price)
print("Mode Price -", mode_price)

mean_reviews = np.mean(data['Reviews'])
median_reviews = np.median(data['Reviews'])
mode_reviews = stats.mode(data['Reviews'])

print("Mean Reviews -", mean_reviews)
print("Median Reviews -", median_reviews)
print("Mode Reviews -", mode_reviews)

mode_genre = data['Genre'].value_counts().index[0]
print("Mode of Feature Genre -", mode_genre)
