import pandas as pd

df = pd.read_csv("Electrical Data/MOSFET_ID_VDS.csv")

print("Columns:")
print(df.columns)

print("\nShape:")
print(df.shape)

print("\nSummary Statistics:")
print(df.describe())