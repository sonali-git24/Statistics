##################################
# Import Libraries
##################################

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns



data = pd.read_csv('TitanicDataset.csv')
print(data.head())


##################################
# Passengers belonging to which Gender survived the most
##################################

sns.countplot(x='Gender', hue='Survived', data=data)
plt.title('Survival by Gender')
plt.show()


##################################
# Passengers belonging to which Pclass survived the most / least
##################################

sns.countplot(x='Pclass', hue='Survived', data=data)
plt.title('Survival by Passenger Class')
plt.show()


##################################
# Highest number of passengers belong to which Age
##################################

sns.histplot(data['Age'], bins=40, kde=False)
plt.title('Age Distribution')
plt.xlabel('Age')
plt.ylabel('Count')
plt.show()


##################################
# Highest number of passengers belong to which Gender
##################################

sns.countplot(x='Gender', data=data)
plt.title('Gender Distribution')
plt.show()


##################################
# Association between SibSp and Survived
##################################

sns.countplot(x='Survived', hue='SibSp', data=data, palette='mako')
plt.title('Survived vs SibSp')
plt.show()


##################################
# Association between Parch and Survived
##################################

sns.countplot(x='Survived', hue='Parch', data=data, palette='mako')
plt.title('Survived vs Parch')
plt.show()


##################################
# Distribution of Fare
##################################

sns.histplot(data['Fare'], kde=True)
plt.title('Fare Distribution')
plt.show()


##################################
# Age group of majority of people in Pclass = 1
##################################

sns.boxplot(x='Pclass', y='Age', data=data, palette='winter')
plt.title('Age vs Passenger Class')
plt.show()


##################################
# Correlation with Target Variable (Survived)
##################################
numeric_data = data.select_dtypes(include=np.number)

plt.figure(figsize=(8,6))
sns.heatmap(numeric_data.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()

