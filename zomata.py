# Import Library
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_excel("zomato_data.xlsx") 

# 1. First 5 Records
print("First 5 Records")
print(df.head())

# 2. Last 5 Records
print("\nLast 5 Records")
print(df.tail())

# 3. Dataset Information
print("\nDataset Information")
df.info()

print("\nTolist")
print(df.columns.tolist())

# 4. Statistical Summary
print("\nStatistical Summary")
print(df.describe())

# 5. Shape of Dataset
print("\nShape of Dataset")
print(df.shape)

# Missing Values
print("\nMissing Values")
print(df.isnull().sum())

# Duplicate Records
print("\nDuplicate Records")
print(df.duplicated().sum())

# Column Names
print("\nColumns in Dataset")
print(df.columns)

# Unique Cities 
print("\nUnique Cities")
print(df["City"].unique())

# City Count 
print("\nCity Count")
print(df["City"].value_counts())

# Histogram
sns.histplot(df["Rating"], bins=10)
plt.show()

# Count Plot
sns.countplot(x="City", data=df)
plt.xticks(rotation=90)
plt.show()

# Scatter Plot
sns.scatterplot(x="Average Cost for two", y="Rating", data=df)
plt.show()

# Box Plot
sns.boxplot(y=df["Rating"])
plt.show()

# Heatmap
sns.heatmap(df.select_dtypes(include="number").corr(), annot=True)
plt.show()