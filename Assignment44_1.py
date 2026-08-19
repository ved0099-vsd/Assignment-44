import pandas as pd

Border = "-" * 50

data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

print(Border)
print("Student Marks DataFrame")
print(Border)

df = pd.DataFrame(data)

print(df)

print(Border)
print("Shape : ", df.shape)
print("Columns : ", df.columns.tolist())
print("Data Types : ")
print(df.dtypes)