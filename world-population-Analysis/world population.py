
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

fd=pd.read_csv("world_population_data.csv")
a=pd.DataFrame(fd)
print(a)
print(a.info())
print(a.describe())
print(a.isna().sum())
print(a.duplicated().sum())
print(a["country"].nunique())

b=a.groupby("continent") ["2023 population"].sum()
print(b)

sns.barplot(x=b.index,y=b.values)
plt.xlabel("CONTINENT")
plt.ylabel("2023 POP")
plt.title("2023 Popul vs Continent")
plt.show()

c=a.groupby("continent") [["2023 population","2022 population","2020 population"]].sum().reset_index()
print(c)

a["world percentage"]=a["world percentage"].str.replace("%"," ",regex=True)
a["world percentage"] = a["world percentage"].astype(float)
d=a.groupby("continent") ["world percentage"].sum()
print(d)
plt.figure(figsize=(10,10))
plt.pie(d.values,labels=d.index,autopct="%1.2f",startangle=90)
plt.title("World Population Share by Continent")
plt.show()

a.rename(columns={"density (km²)" : "density(km2)"} , inplace=True)
sns.scatterplot(x="2023 population",y="density(km2)",data=a)
plt.title("Population and density scatter plot")
plt.show()