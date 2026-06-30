import numpy as np
import pandas as pd

df=pd.read_csv('amazon.csv')

#初步了解
print(df.head())
print(df.info())
print(df.describe())
print(df.columns)

#质量检查
print("各列空值数量:")
print(df.isnull().sum())
print("重复值数量:")
print(df.duplicated().sum())

print("数据类型:")
print(df.dtypes)

#检查缺失值
print(df[df["rating_count"].isnull()])
#删除缺失值
df = df.dropna(subset=["rating_count"])


#转换数据类型
df["discounted_price"] = (
    df["discounted_price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

df["actual_price"] = (
    df["actual_price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

print(df["discounted_price"].head())

df["discount_percentage"] = (
    df["discount_percentage"]
    .str.replace("%", "", regex=False)
    .astype(float)
)

print(df["rating"].unique())

df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

print(df["category"].value_counts())

df = df.dropna(subset=["rating"])

df["rating_count"] = (
    df["rating_count"]
    .str.replace(",", "", regex=False)
    .astype(int)
)

print(df.dtypes)

df.to_csv("amazon_clean.csv", index=False)

print("数据清洗完成！")
print(df.shape)