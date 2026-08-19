import pandas as pd

Border = "-" * 50

data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

df = pd.DataFrame(data)

print(Border)
print("Original DataFrame")
print(Border)

print(df)

df = df.drop(columns=["English"])

print(Border)
print("DataFrame After Dropping English")
print(Border)

print(df)