import pandas as pd

Border = "-" * 50

data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

df = pd.DataFrame(data)

df["Total"] = df["Math"] + df["Science"] + df["English"]

print(Border)
print("Before Sorting")
print(Border)

print(df)

df = df.sort_values(by="Total", ascending=False)

print(Border)
print("After Sorting by Total")
print(Border)

print(df)