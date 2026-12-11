import pandas as pd
from pathlib import Path

#Find project folder
BASE_DIR = Path(__file__).resolve().parent.parent

#File locations
input_file = BASE_DIR/"Input"/"messy_data.xlsx"
output_file = BASE_DIR/"Output"/"cleaned_output.xlsx"

#Read Excel file
df = pd.read_excel(input_file)

#Cleaning missing Values
if "Age" in df.columns:
    df["Age"] = df["Age"].fillna(df["Age"].median())

if "City" in df.columns:
    df["City"] = df["City"].fillna("Unknown")

if "Salary" in df.columns:
    df["Salary"] = df["Salary"].fillna(df["Salary"].median())

#Save Cleaned Excel file
df.to_excel(output_file,index = False)

print("Data cleaning completed")
print(f"Saved to: {output_file}")
