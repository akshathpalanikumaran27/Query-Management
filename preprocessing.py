import pandas as pd

file_path = "raw_data.csv"
df = pd.read_csv(file_path)

for col in df.columns:
    if df[col].dtype in ['float64', 'int64']:
        df[col].fillna(df[col].mean(), inplace=True)
    else:
        df[col].fillna(df[col].mode()[0], inplace=True)

numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
df[numeric_cols] = df[numeric_cols].abs()

df["Price"] = df["Price"].astype(int)
df["Mileage"] = df["Mileage"].astype(int)

df = df.drop_duplicates()

for col in ["Mileage", "Price"]:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    df = df[(df[col] >= Q1 - 1.5 * IQR) & (df[col] <= Q3 + 1.5 * IQR)]

processed_path = "car_sales_data.csv"
df.to_csv(processed_path, index=False)



