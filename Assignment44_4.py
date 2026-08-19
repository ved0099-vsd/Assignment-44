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
print("Students Scoring More Than 85 in Science")
print(Border)

Result = df[df["Science"] > 85]

print(Result)