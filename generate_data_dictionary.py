"""
ApexPlanet Task 1 - Data Dictionary Generator
Reads the raw dataset and generates a data dictionary automatically.

Input : ApexPlanet_DataAnalytics_Dataset.xlsx
Output: data_dictionary.xlsx
"""

import pandas as pd

df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset.xlsx", sheet_name="Sales_Dataset")

# Descriptions and business relevance for each column (edit these as you like)
descriptions = {
    "Order_ID": "Unique identifier for each order",
    "Order_Date": "Date the order was placed",
    "Customer_ID": "Unique identifier for each customer",
    "Customer_Name": "Name of the customer",
    "Age": "Age of the customer in years",
    "Gender": "Gender of the customer",
    "City": "City where the order was placed",
    "Product": "Product purchased",
    "Category": "Category the product belongs to",
    "Quantity": "Number of units purchased",
    "Unit_Price": "Price per unit (in INR)",
    "Total_Sales": "Total revenue for the order (Quantity x Unit_Price)",
}

relevance = {
    "Order_ID": "Primary key for tracking individual transactions",
    "Order_Date": "Enables trend, seasonality, and time-series analysis",
    "Customer_ID": "Enables customer-level analysis (repeat buyers, CLV)",
    "Customer_Name": "Reference/display only, not used in aggregation",
    "Age": "Enables age-group segmentation for marketing",
    "Gender": "Demographic segmentation",
    "City": "Regional sales performance analysis",
    "Product": "Product-level performance tracking",
    "Category": "Category-level performance, cross-sell analysis",
    "Quantity": "Drives revenue; useful for demand forecasting",
    "Unit_Price": "Pricing strategy, margin analysis",
    "Total_Sales": "Core revenue metric",
}

data_dict = pd.DataFrame({
    "Column Name": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": df.isnull().sum().values,
    "Description": [descriptions.get(col, "") for col in df.columns],
    "Business Relevance": [relevance.get(col, "") for col in df.columns],
})

data_dict.to_excel("data_dictionary.xlsx", index=False)
print(data_dict)
print("\nSaved data_dictionary.xlsx")