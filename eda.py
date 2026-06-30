import pandas as pd

df = pd.read_csv("amazon_clean.csv")

df["main_category"] = df["category"].str.split("|").str[0]

print(df["main_category"].value_counts())