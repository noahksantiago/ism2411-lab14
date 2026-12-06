import pandas as pd
print("\nExercise 1:")
df = pd.read_csv("data/messy_sales.csv")
print("Dataset information:")
df.info()
print("\nMissing values by column:")
print(df.isnull().sum())
print("\nMissing value percentages:")
print((df.isnull().sum() / len(df) * 100).round(2))
print("\nOriginal shape:")
print(df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nExercise 2:")
df.columns = df.columns.str.lower().str.replace(" ", "_")
print("Updated column names:")
print(df.columns.tolist())

print("\nExercise 3:")
print("Shape before cleaning:")
print(df.shape)
df = df.dropna(subset=["order_id", "order_date"]).copy()
mean_quantity = df.loc[
    df["quantity_sold"] != 9999, "quantity_sold"
].mean()
df["quantity_sold"] = df["quantity_sold"].fillna(
    round(mean_quantity)
)
print("Shape after cleaning:")
print(df.shape)
print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nExercise 4:")
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)
print("Dates converted to NaT:")
print(df["order_date"].isnull().sum())
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)
print("\nUpdated data types:")
print(df.dtypes)

print("\nExercise 5:")
duplicate_count = df.duplicated().sum()
print("Number of duplicate rows:")
print(duplicate_count)
df = df.drop_duplicates().copy()
print("\nShape after removing duplicates:")
print(df.shape)

print("\nExercise 6:")
print("Descriptive statistics:")
print(df.describe())
print("\nNegative revenue transactions:")
print((df["revenue"] < 0).sum())
print("\nNumber of 9999 quantity placeholders:")
print((df["quantity_sold"] == 9999).sum())
df = df[df["quantity_sold"] != 9999].copy()
print("\nShape after removing placeholders:")
print(df.shape)
print("\nDescriptive statistics after removing placeholders:")
print(df.describe())

print("\nExercise 7:")
df.to_csv("data/clean_sales.csv", index=False)
print("Cleaned CSV saved successfully.")
reloaded = pd.read_csv("data/clean_sales.csv")
print("\nReloaded without parse_dates:")
reloaded.info()
reloaded_dates = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)
print("\nReloaded with parse_dates:")
reloaded_dates.info()
print("\nFinal dataset shape:")
print(reloaded_dates.shape)