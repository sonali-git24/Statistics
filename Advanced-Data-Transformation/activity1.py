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

data = pd.read_csv('TitanicDataset.csv')
print(data.head())


##################################
# Minimum and Maximum Age
##################################

print('Minimum Age :', data['Age'].min())
print('Maximum Age :', data['Age'].max())


##################################
# Binning Age Feature
##################################

bins = [0, 15, 30, 45, 60, 75]
age_labels = ['Young', 'Young-Adult', 'Middle Aged', 'Middle-Older Age', 'Senior']

data['binned_age'] = pd.cut(data['Age'], bins=bins, labels=age_labels)

print(data[['Age', 'binned_age']].head())


##################################
# Bar Plot for Binned Age
##################################

data['binned_age'].value_counts().plot(kind='bar')
plt.title('Passenger Age Distribution')
plt.xlabel('Age Groups')
plt.ylabel('Count')
plt.show()


##################################
# Distribution & Skewness Check
##################################

labels = ['PassengerId','Survived','Pclass','Age','SibSp','Parch','Fare']

for label in labels:
    print(f'Distribution of {label}')
    sns.histplot(data[label], kde=True)
    plt.show()
    print('Skewness -', data[label].skew())
    print('-'*40)


##################################
# Conclusion:
# SibSp, Parch, Fare are highly skewed
##################################


##################################
# Log Transformation (Correct Way)
##################################

data['log_SibSp'] = np.log1p(data['SibSp'])
data['log_Parch'] = np.log1p(data['Parch'])
data['log_Fare'] = np.log1p(data['Fare'])

print(data[['log_SibSp','log_Parch','log_Fare']].head())
