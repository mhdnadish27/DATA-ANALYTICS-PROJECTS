import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

f=pd.read_csv("shopping_trends.csv")
a=pd.DataFrame(f)
print(a.head(2))
print(a.info())
print(a.describe())
print(a.isna().sum())
print(a.duplicated().sum())

a["Purchase amount (RS)"]=a["Purchase Amount (USD)"]*80
print(a.head())

b=a["Gender"].value_counts()
print(b)


item=a["Item Purchased"].unique()
print(item)

itemgrp=a.groupby("Item Purchased") ["Gender"].value_counts()
print(itemgrp)

catepur=a.groupby("Category") ["Purchase amount (RS)"].mean().sort_values(ascending=False)
print(catepur)
plt.pie(catepur.values,autopct="%1.2f%%",labels=catepur.index)
plt.title("Purchase amount (RS) of Category")
plt.legend()
plt.show()

season=a.groupby("Season") ["Purchase amount (RS)"].sum()
print(season)

print((a["Age"] < 25).sum())

payment_method=a["Preferred Payment Method"].value_counts()
print(payment_method)

pv=pd.pivot_table(a,values="Purchase amount (RS)",index="Location",columns="Item Purchased",aggfunc="mean")
print(pv.head(3))

size=a.groupby("Size") ["Gender"].value_counts()
print(size)

season=a.groupby("Season") ["Review Rating"].median()
print(season)
plt.bar(season.index,season.values)
plt.title("Season vs RRmedian")
plt.xlabel("season")
plt.ylabel("RRmedium")
plt.show()

RR_Gender=a.boxplot(column="Review Rating",by="Gender")
plt.xlabel("Gender")
plt.ylabel("Review Rating")
plt.title("RR Distribution by gender")
plt.show()