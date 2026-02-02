##################################
# Import Libraries
##################################

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


##################################
# Import Dataset
##################################

# Load dataset
data = pd.read_csv('Bestsellers with categories.csv')   # change name if needed

# Display first 5 rows
print("First 5 rows of dataset:\n")
print(data.head())


##################################
# Check for Null Values
##################################

print("\nMissing values in dataset:\n")
print(data.isnull().sum())


##################################
# Handle Missing Values
##################################

# Numerical → median
# Categorical → mode
for col in data.columns:
    if data[col].dtype in ['int64', 'float64']:
        data[col] = data[col].fillna(data[col].median())
    else:
        data[col] = data[col].fillna(data[col].mode()[0])


##################################
# Frequency of Categories for Genre
##################################

print("\nFrequency of Genre:\n")
genre_freq = data['Genre'].value_counts()
print(genre_freq)


##################################
# Median Value of Feature Genre
##################################
# (Convert categorical Genre to codes)

data['Genre_cat'] = data['Genre'].astype('category')

median_index = int(np.median(data['Genre_cat'].cat.codes))
median_genre = data['Genre_cat'].cat.categories[median_index]

print("\nMedian Genre:", median_genre)


##################################
# Bar Chart for Genre
##################################

plt.figure(figsize=(6,4))
sns.countplot(x='Genre', data=data)
plt.title('Bar Chart of Genre')
plt.xlabel('Genre')
plt.ylabel('Count')
plt.show()


##################################
# Pie Chart for Genre
##################################

plt.figure(figsize=(6,6))
data['Genre'].value_counts().plot.pie(
    autopct='%1.1f%%',
    startangle=90
)
plt.title('Pie Chart of Genre')
plt.ylabel('')
plt.show()


##################################
# Create DataFrame with Numerical Features
##################################

num_data = data.select_dtypes(include=['int64', 'float64'])

print("\nNumerical Data:\n")
print(num_data.head())


##################################
# Boxplot to Check Spread of Numerical Features
##################################

for col in num_data.columns:
    plt.figure()
    plt.boxplot(num_data[col])
    plt.title(f'Boxplot of {col}')
    plt.ylabel(col)
    plt.show()


##################################
# Data Transformation (Standardization)
##################################

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
num_data_scaled = scaler.fit_transform(num_data)

print("\nScaled Numerical Data (first 5 rows):\n")
print(num_data_scaled[:5])
