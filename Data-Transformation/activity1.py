####**Import Libraries**

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""####**Import Dataset**"""
# Import dataset
data = pd.read_csv('TitanicDataset.csv')

print(data.head(5))

"""####**Check Null Values**"""

print(data.dtypes)

"""#### **Nominal and Ordinal Categorical Features -**


"""

# Nominal Categorical Variables
nominal_cat = ['Name','Ticket','Cabin']

# Ordinal Categorical Variables
ordinal_cat = ['Embarked','Gender']

"""#### **Median value of feature Gender and Embarked**"""
# Normalize case first
data['Gender'] = data['Gender'].str.capitalize()

gender_categories = ['Female', 'Male']
data['Gender'] = pd.Categorical(
    data['Gender'],
    categories=gender_categories,
    ordered=True
)

median_gender = gender_categories[int(np.median(data['Gender'].cat.codes))]
print("Median Gender:", median_gender)

data['Embarked'] = data['Embarked'].str.upper()

embarked_categories = ['S', 'C', 'Q']
data['Embarked'] = pd.Categorical(
    data['Embarked'],
    categories=embarked_categories,
    ordered=True
)

median_embarked = embarked_categories[int(np.median(data['Embarked'].cat.codes))]
print("Median Embarked:", median_embarked)
