#AIRLINE
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

fd=pd.read_csv("airline_flight.csv")
a=pd.DataFrame(fd)

a.drop(columns="index",inplace=True)
print(a.head())
print(a.info())
print(a.describe())
print(a.duplicated().sum())
print(a.isna().sum())

print(a[a["price"]==35145.000000])

a["price"]=a["price"].fillna(a["price"].mean())
a["days_left"]=a["days_left"].fillna(a["days_left"].mean())
a["duration"]=a["duration"].fillna(a["duration"].mean())
a["class"]=a["class"].fillna("Economy")
print(a.isna().sum())

print(a["airline"].nunique())
print(a["airline"].unique())
b=a["airline"].value_counts()
print(b)
sns.barplot(x=b.index,y=b.values)
plt.xlabel("Airline")
plt.ylabel("Numbers")
plt.title("Airline vs total num")
plt.show()

c=a["departure_time"].value_counts()
print(c)

d=a["arrival_time"].value_counts()
print(d)

plt.subplot(1,2,1)
plt.bar(c.index,c.values,color=["r","g"])
plt.title("Depart vs Total")
plt.subplot(1,2,2)
plt.bar(d.index,d.values)
plt.title("Arrival vs Total")
plt.show()

e=a.groupby("airline") ["price"].max()
plt.pie(e.values,labels=e.index,autopct="%1.2f%%",startangle=90)
plt.legend()
plt.title("Airline vs Price")
plt.show()
print(e)

sns.relplot(x="arrival_time",y="price", col="departure_time",data=a,kind="line")
plt.show()

print(a["class"].unique())
x1=a[a["class"]=="Economy"]
print(x1.price.mean())