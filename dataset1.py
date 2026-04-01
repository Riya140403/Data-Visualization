import pandas as pd
import numpy as np

df = pd.read_csv("C:\Users\rittw\Downloads\ddos_dataset_updated_traffic.csv")

print(df.isnull().sum())
print(df.isnull().sum().sum())

numeric_cols = df.select_dtypes(include=[np.number]).columns

outliers = {}

for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outlier_values = df[(df[col] < lower_bound) | (df[col] > upper_bound)][col]
    outliers[col] = outlier_values

for col, values in outliers.items():
    print(col, len(values))

for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outlier_rows = df[(df[col] < lower_bound) | (df[col] > upper_bound)]

    if not outlier_rows.empty:
        print(col)
        print(outlier_rows.head())