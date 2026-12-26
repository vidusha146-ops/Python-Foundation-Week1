import pandas as pd

data = {
    "Name": ["Arun", "Bala", "Charan", "David", "Ezhil"],
    "Age": [20, 21, 20, 22, 21],
    "Marks": [85, 90, 78, 92, 88],
    "Department": ["IT", "CSE", "IT", "ECE", "CSE"]
}

df = pd.DataFrame(data)

print("DATASET")
print(df)

print("\nFIRST FIVE ROWS")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nAVERAGE MARKS")
print(df["Marks"].mean())

print("\nHIGHEST MARKS")
print(df["Marks"].max())

print("\nMISSING VALUES")
print(df.isnull().sum())