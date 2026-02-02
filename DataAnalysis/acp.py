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


# Read CSV
data = pd.read_csv('StudentsPerformance.csv')

print("First 5 rows of dataset:\n")
print(data.head())


####################################
# 1️⃣ Check for Null Values
####################################

print("\nMissing values in dataset:\n")
print(data.isnull().sum())


####################################
# 2️⃣ Handle Missing Values
# Numerical → median
# Categorical → mode
####################################

for col in data.columns:
    if data[col].dtype in ['int64', 'float64']:
        data[col] = data[col].fillna(data[col].median())
    else:
        data[col] = data[col].fillna(data[col].mode()[0])

print("\nMissing values after handling:\n")
print(data.isnull().sum())


####################################
# 3️⃣ Statistical Measures of Numerical Features
####################################

print("\nStatistical summary of numerical features:\n")
print(data.describe())


####################################
# 4️⃣ Count Plot for Categorical Features
####################################

categorical_features = [
    'gender',
    'race/ethnicity',
    'parental level of education',
    'lunch',
    'test preparation course'
]

for feature in categorical_features:
    plt.figure()
    sns.countplot(x=feature, data=data)
    plt.xticks(rotation=45)
    plt.title(f'Count Plot of {feature}')
    plt.show()


####################################
# 5️⃣ Pie Chart for Race/Ethnicity
####################################

data['race/ethnicity'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%',
    figsize=(6,6)
)
plt.title('Race / Ethnicity Distribution')
plt.ylabel('')
plt.show()


####################################
# 6️⃣ Pie Chart for Parental Level of Education
####################################

data['parental level of education'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%',
    figsize=(6,6)
)
plt.title('Parental Level of Education Distribution')
plt.ylabel('')
plt.show()


####################################
# 7️⃣ Gender distribution across Race Groups
####################################

gender_race = pd.crosstab(data['gender'], data['race/ethnicity'])
print("\nGender distribution across race groups:\n")
print(gender_race)


####################################
# 8️⃣ Gender distribution across Lunch Type
####################################

gender_lunch = pd.crosstab(data['gender'], data['lunch'])
print("\nGender distribution across lunch types:\n")
print(gender_lunch)


####################################
# 9️⃣ Distribution and Skewness of Quantitative Features
####################################

numerical_features = ['math score', 'reading score', 'writing score']

for feature in numerical_features:
    plt.figure()
    sns.histplot(data[feature], kde=True)
    plt.title(f'Distribution of {feature}')
    plt.show()
    print(f"Skewness of {feature}: {data[feature].skew()}")


####################################
# 🔟 Association between Gender and Math Score
####################################

plt.figure()
sns.boxplot(x='gender', y='math score', data=data)
plt.title('Gender vs Math Score')
plt.show()


####################################
# 11️⃣ Correlation Heatmap
####################################

plt.figure(figsize=(8,6))
sns.heatmap(data[numerical_features].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()
