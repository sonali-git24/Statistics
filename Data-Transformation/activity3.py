#### ================================
#### Import Libraries
#### ================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# Read dataset
data = pd.read_csv('TitanicDataset.csv')

# Display first 5 rows
print(data.head())


#### ================================
#### Dataset Information
#### ================================

print("\nData Types:\n")
print(data.dtypes)

print("\nMissing Values:\n")
print(data.isnull().sum())


#### ================================
#### Create Dataset with Numerical Features Only
#### ================================

num_data = data.drop(['Name', 'Ticket', 'Cabin', 'Embarked', 'Gender'], axis=1)

print("\nNumerical Dataset:\n")
print(num_data.head())


#### ================================
#### Boxplots for Numerical Features
#### ================================

labels = num_data.columns

for label in labels:
    plt.figure()
    plt.boxplot(num_data[label])
    plt.title(f'Distribution of {label}')
    plt.ylabel(label)
    plt.show()


#### ================================
#### Conclusion
#### ================================
# Outliers are present in multiple numerical features.
# Hence, standardization is required.


#### ================================
#### Scaling Numerical Features
#### ================================

from sklearn.preprocessing import StandardScaler

# Separate features and target
X = num_data.drop(['Survived', 'PassengerId'], axis=1)
y = num_data['Survived']

# Apply StandardScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("\nScaled Feature Sample:\n")
print(X_scaled[:5])


#### ================================
#### Boxplot After Scaling (Optional)
#### ================================

plt.figure(figsize=(8,5))
plt.boxplot(X_scaled)
plt.title("Boxplot After Standardization")
plt.show()
