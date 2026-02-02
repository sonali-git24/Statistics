############################################
# Import Libraries
############################################

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


############################################
# Import Dataset
############################################

# Load dataset
data = pd.read_csv('Bestsellers with categories.csv')   # change filename if needed

print("First 5 rows of dataset:\n")
print(data.head())


############################################
# 1. Check for Null Values
############################################

print("\nMissing values in dataset:\n")
print(data.isnull().sum())


############################################
# 2. Handle Missing Values
############################################
# Numerical → median
# Categorical → mode

for col in data.columns:
    if data[col].dtype in ['int64', 'float64']:
        data[col] = data[col].fillna(data[col].median())
    else:
        data[col] = data[col].fillna(data[col].mode()[0])

print("\nMissing values after handling:\n")
print(data.isnull().sum())


############################################
# 3. Check if Categorical Features Need Category Combining
############################################

categorical_cols = data.select_dtypes(include='object').columns

print("\nCategory counts:\n")
for col in categorical_cols:
    print(f"\n{col}:\n")
    print(data[col].value_counts())

# (Observation step – if a category has very few values,
# it may be combined with similar categories)


############################################
# 4. Bin User Rating into Categories
############################################
# Good: rating < 4.5
# Excellent: rating >= 4.5

bins = [0, 4.5, 5.0]
labels = ['Good', 'Excellent']

data['User_Rating_Category'] = pd.cut(
    data['User Rating'],
    bins=bins,
    labels=labels,
    include_lowest=True
)

print("\nUser Rating Categories:\n")
print(data[['User Rating', 'User_Rating_Category']].head())


############################################
# 5. Check Skewness of Numerical Features
############################################

num_cols = data.select_dtypes(include=['int64', 'float64']).columns

print("\nSkewness of numerical features:\n")
for col in num_cols:
    print(f"{col} : {data[col].skew()}")


############################################
# 6. Association between User Rating and Genre
############################################

# Boxplot (numerical vs categorical)
plt.figure(figsize=(8,5))
sns.boxplot(x='Genre', y='User Rating', data=data)
plt.title('User Rating vs Genre')
plt.xticks(rotation=30)
plt.show()


############################################
# 7. Association between User Rating and Price
############################################

# Scatter plot (numerical vs numerical)
plt.figure(figsize=(6,4))
plt.scatter(data['Price'], data['User Rating'])
plt.xlabel('Price')
plt.ylabel('User Rating')
plt.title('User Rating vs Price')
plt.show()
