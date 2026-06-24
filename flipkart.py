# import pandas as pd
# df=pd.read_csv("flipkart_mobiles_dataset_2026.csv")
# print(df.head())
# # print("file loaded")
# print(df.columns)
import pandas as pd

# Load Dataset
df = pd.read_csv("flipkart_mobiles_dataset_2026.csv")

# Basic Information
print("===== DATASET INFO =====")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

# Null Values
print("\n===== NULL VALUES =====")
print(df.isnull().sum())

# Remove Duplicates
df.drop_duplicates(inplace=True)

# Top 10 Brands
print("\n===== TOP 10 BRANDS =====")
print(df["brand"].value_counts().head(10))

# Average Price
print("\n===== AVERAGE PRICE =====")
print(df["price"].mean())

# Most Expensive Mobile
print("\n===== MOST EXPENSIVE MOBILE =====")
print(df.loc[df["price"].idxmax(), ["model", "brand", "price"]])

# Cheapest Mobile
print("\n===== CHEAPEST MOBILE =====")
print(df.loc[df["price"].idxmin(), ["model", "brand", "price"]])

# Top Rated Mobiles
print("\n===== TOP RATED MOBILES =====")
print(
    df[["model", "brand", "rating"]]
    .sort_values(by="rating", ascending=False)
    .head(10)
)

# Brand Wise Average Price
print("\n===== BRAND WISE AVERAGE PRICE =====")
print(
    df.groupby("brand")["price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

# Save Cleaned Data
df.to_csv("cleaned_flipkart_mobile_data.csv", index=False)

print("\nCleaned file saved successfully!")