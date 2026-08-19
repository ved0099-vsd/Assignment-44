import pandas as pd
import numpy as np

Border = "-" * 50

data2 = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [np.nan, 76, 88],
    "Science": [91, np.nan, 85]
}

df = pd.DataFrame(data2)

print(Border)
print("DataFrame Before Filling Missing Values")
print(Border)

print(df)

print(Border)
print("Missing Values")
print(Border)

print(df.isnull().sum())

# Fill missing Math values with Math column mean
df["Math"] = df["Math"].fillna(df["Math"].mean())

# Fill missing Science values with Science column mean
df["Science"] = df["Science"].fillna(df["Science"].mean())

print(Border)
print("DataFrame After Filling Missing Values")
print(Border)

print(df)