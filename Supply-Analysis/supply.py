                                                     #SUPPLY
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

f=pd.read_csv("supply.csv")
a=pd.DataFrame(f)
a["Date"]=pd.to_datetime(a["Date"])
b=a.isna().sum()
c=a.duplicated().sum()
print(a.info())

d=a.groupby("Category") ["Product Name"].unique()

Category_Revenue=a.groupby("Category") ["Revenue"].sum().sort_values(ascending=False)
print(Category_Revenue)
plt.bar(Category_Revenue.index,Category_Revenue.values)
plt.xlabel("Category")
plt.ylabel("Revenue Sum")
plt.title("Cate vs Reve")
plt.show()

Loc_Pla_Revenue=a.groupby(["Location","Platform"]) ["Revenue"].sum()
print(Loc_Pla_Revenue)

Product_Revenue=a.groupby("Product Name") ["Revenue"].sum().sort_values(ascending=False)
print(Product_Revenue)

a["Return Rate"] = a["Units Returned"] / a["Units Sold"]
print(a)

category_return=a.groupby("Category") ["Return Rate"].mean().sort_values(ascending=True)
print(category_return)
sns.barplot(x=category_return.index,y=category_return.values)
plt.xlabel("Category")
plt.ylabel("Mean Revenue")
plt.title("Categ vs Mean Revenue")
plt.show()

a["Net Revenue"] = a["Revenue"] - (a["Units Returned"] * a["Price"])
print(a)
