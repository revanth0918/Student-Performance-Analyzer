import pandas as pd

df = pd.read_csv("data/students.csv")

print("Student Performance Analysis")
print("-" * 30)

print(f"Average Marks: {df['Marks'].mean():.2f}")
print(f"Highest Marks: {df['Marks'].max()}")
print(f"Lowest Marks: {df['Marks'].min()}")

def grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 75:
        return "B"
    elif mark >= 60:
        return "C"
    else:
        return "D"

df["Grade"] = df["Marks"].apply(grade)

print(df[["Name", "Marks", "Grade"]])