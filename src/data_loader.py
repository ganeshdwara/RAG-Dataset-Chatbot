
import pandas as pd

# Load the dataset
file_path = "data/college_faq.csv"
df = pd.read_csv(file_path, sep="\t")

print("First 5 records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nDataset Shape:")
print(df.shape)
