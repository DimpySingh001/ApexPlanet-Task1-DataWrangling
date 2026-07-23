"""
ApexPlanet Task 1 - Data Immersion & Wrangling

"""

import pandas as pd
import numpy as np


# 1. LOAD DATA

df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset.xlsx", sheet_name="Sales_Dataset")
print(f"Loaded {df.shape[0]} rows, {df.shape[1]} columns")


# 2. DATA QUALITY ASSESSMENT (profiling)

print("\nMissing values:\n", df.isnull().sum())
print("\nFully duplicate rows:", df.duplicated().sum())
print("Duplicate Order_IDs:", df["Order_ID"].duplicated().sum())


# 3. HANDLE MISSING VALUES

# Age: impute with median age, and flag which rows were imputed
df["Age_Imputed"] = df["Age"].isnull()
df["Age"] = df["Age"].fillna(df["Age"].median()).astype(int)

# City: fill missing with "Unknown", flag which rows were imputed
df["City_Imputed"] = df["City"].isnull()
df["City"] = df["City"].fillna("Unknown")

# 4. HANDLE DUPLICATE Order_IDs


dup_mask = df["Order_ID"].duplicated(keep=False)
suffix = df.groupby("Order_ID").cumcount().astype(str)
df.loc[dup_mask, "Order_ID"] = df.loc[dup_mask, "Order_ID"] + "-" + suffix[dup_mask]

# 5. STANDARDIZE / TRANSFORM DATA TYPES

df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="%Y-%m-%d")


# 6. VALIDATE CALCULATED FIELD

calc_mismatch = (df["Quantity"] * df["Unit_Price"] - df["Total_Sales"]).abs() > 0.01
print("\nRows where Total_Sales != Quantity x Unit_Price:", calc_mismatch.sum())

df["Order_Year"] = df["Order_Date"].dt.year
df["Order_Month"] = df["Order_Date"].dt.month
df["Order_Weekday"] = df["Order_Date"].dt.day_name()

bins = [17, 25, 35, 45, 55, 65]
labels = ["18-25", "26-35", "36-45", "46-55", "56-65"]
df["Age_Group"] = pd.cut(df["Age"], bins=bins, labels=labels, include_lowest=True)


print("\nFinal missing values check:\n", df.isnull().sum())
print("Final shape:", df.shape)

df.to_csv("cleaned_sales_dataset.csv", index=False)
print("\nSaved cleaned_sales_dataset.csv")