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
print("Before Replacement")
print(Border)

print(df)

df["Name"] = df["Name"].replace("Pooja", "Puja")

print(Border)
print("After Replacement")
print(Border)

print(df)