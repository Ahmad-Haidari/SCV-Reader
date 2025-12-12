import pandas as pd

df = pd.read_csv("data.csv")
df = df.dropna()
df.to_csv("clean_data.csv", index=False)

print("Cleaned file saved.")
