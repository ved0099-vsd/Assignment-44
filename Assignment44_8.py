import pandas as pd
import matplotlib.pyplot as plt

Border = "-" * 50

data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

df = pd.DataFrame(data)

print(Border)
print("Line Chart of Amit's Marks")
print(Border)

Amit = df[df["Name"] == "Amit"].iloc[0]

Subjects = ["Math", "Science", "English"]

Marks = [
    Amit["Math"],
    Amit["Science"],
    Amit["English"]
]

print("Amit's Marks : ")
print(Marks)

plt.plot(Subjects, Marks, marker="o")

plt.title("Amit's Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.grid()
plt.show()