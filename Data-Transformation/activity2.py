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

sns.set_style('whitegrid')

# Survival count
sns.countplot(x='Survived', data=data, palette='winter')
plt.title('Survival Count')
plt.show()

# Gender vs Survival
sns.countplot(x='Gender', hue='Survived', data=data, palette='winter')
plt.title('Survival by Gender')
plt.show()

# Embarked
sns.countplot(x='Embarked', data=data)
plt.title('Passengers by Embarkation Port')
plt.xticks(rotation=30, fontsize=14)
plt.show()
