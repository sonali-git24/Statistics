####**Import Libraries**

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""####**Import Dataset**"""



# Import dataset
data = pd.read_csv('TitanicDataset.csv')

data.head(5)

"""####**Check Null Values**"""

data.isnull().sum()

"""**Null values present in Cabin -**

#### **Boxplot of Feature Age and Pclass**
"""

plt.boxplot(data['Age'])
plt.title('Age distribution')
plt.show()

plt.boxplot(data['Pclass'])
plt.title('Passenger Class distribution')
plt.show()