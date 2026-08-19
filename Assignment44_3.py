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
print("Before Adding Total")
print(Border)

print(df)

df["Total"] = df["Math"] + df["Science"] + df["English"]

print(Border)
print("After Adding Total")
print(Border)

print(df)