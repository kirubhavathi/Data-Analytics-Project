import pandas as pd

# Load dataset
df = pd.read_excel("Dataset for Data Analytics.xlsx")

# Missing values count
print("Missing Values:")
print(df.isna().sum())

# Duplicate OrderID count before cleaning
print("\nDuplicate OrderIDs:", df["OrderID"].duplicated().sum())

# Fill missing CouponCode values
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

# Remove duplicate rows
df = df.drop_duplicates()

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Check invalid dates
print("\nInvalid Dates:", df["Date"].isna().sum())

# Save cleaned dataset
df.to_excel("Cleaned_Dataset.xlsx", index=False)

print("\nData Cleaning Completed Successfully!")