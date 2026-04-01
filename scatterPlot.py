import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\rittw\Downloads\python file\ddos_dataset_updated_traffic.csv")

for col in df.columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')

numeric_cols = df.select_dtypes(include=['number']).columns

x = numeric_cols[0]
y = numeric_cols[1]

df[x] = df[x].fillna(0)
df[y] = df[y].fillna(0)

plt.scatter(df[x], df[y])

plt.xlabel(x)
plt.ylabel(y)
plt.title("Scatter Plot")

plt.show()