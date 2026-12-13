import pandas as pd

# Load dataset
df = pd.read_csv("data/college_faq.csv",sep="\t")

# Convert each row into a text document
documents = []

for index, row in df.iterrows():

    text = f"""
    Category: {row['category']}
    Question: {row['question']}
    Answer: {row['answer']}
    """

    documents.append(text.strip())

# Display documents
print("Total Documents:", len(documents))

print("\nFirst Document:")
print(documents[0])