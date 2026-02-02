####################################
# Import Libraries
####################################

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")


####################################
# Import Dataset
####################################


data = pd.read_csv('Iris.csv')
print(data.head())


####################################
# Check Null Values
####################################

print("\nNull values in dataset:")
print(data.isnull().sum())

# Conclusion:
# No null values are present


####################################
# Statistical Information
####################################

print("\nStatistical summary:")
print(data.describe())


####################################
# Boxplot for all numerical features
# (Check for outliers)
####################################

labels = ['Id','SepalLengthCm','SepalWidthCm','PetalLengthCm','PetalWidthCm']

for label in labels:
    plt.figure()
    sns.boxplot(x=data[label])
    plt.title(f'Boxplot of {label}')
    plt.show()

# Conclusion:
# SepalWidthCm shows presence of outliers


####################################
# Correlation between features
####################################

plt.figure(figsize=(8,6))
sns.heatmap(data[labels].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()


####################################
# Distribution of features
####################################

for label in labels:
    plt.figure()
    sns.histplot(data[label], kde=True)
    plt.title(f'Distribution of {label}')
    plt.show()


####################################
# Skewness of numerical features
####################################

print("\nSkewness of features:")
for label in labels:
    print(f"{label} : {data[label].skew()}")
