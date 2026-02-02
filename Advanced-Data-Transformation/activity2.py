import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


data = pd.read_csv('TitanicDataset.csv')


# Association between Embarked and Age
sns.boxplot(data=data, x='Embarked', y='Age')
plt.title('Age vs Embarked')
plt.show()


# Association between Survived and Fare
plt.scatter(data['Fare'], data['Survived'])
plt.xlabel('Fare')
plt.ylabel('Survived')
plt.title('Survived vs Fare')
plt.show()


# Association between Survived and Parch
plt.scatter(data['Parch'], data['Survived'])
plt.xlabel('Parch')
plt.ylabel('Survived')
plt.title('Survived vs Parch')
plt.show()


# Association between Survived and SibSp
plt.scatter(data['SibSp'], data['Survived'])
plt.xlabel('SibSp')
plt.ylabel('Survived')
plt.title('Survived vs SibSp')
plt.show()


# Association between Gender and Embarked
association_categorical = pd.crosstab(data['Gender'], data['Embarked'])
print(association_categorical)

sns.heatmap(association_categorical, annot=True, fmt='d', cmap='Blues')
plt.title('Gender vs Embarked')
plt.show()
