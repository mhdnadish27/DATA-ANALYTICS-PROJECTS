import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

fd=pd.read_csv("Netflix Userbase.csv")
a=pd.DataFrame(fd)
print(a.head(5))
print(a.info())
print(a.isna().sum())
a.set_index("User ID",inplace=True)
print(a.head(3))

a["Join Date"]=pd.to_datetime(a["Join Date"])
a["Last Payment Date"]=pd.to_datetime(a["Last Payment Date"])
print(a.info())
print(a.head(5))
subsc_sum=a.groupby("Subscription Type") ["Subscription Type"].value_counts()
print(subsc_sum)

a.rename(columns={"Monthly Revenue":"Monthly Revenue $"},inplace=True)
print(a.head(3))
print(a["Country"].unique())
count_sub=a.groupby("Country") ["Subscription Type"].value_counts()
print(count_sub)

count_country = (
    a[a["Age"] > 18]
    .groupby("Country")
    .size()
)

print(count_country)
plt.pie(count_country.values,labels=count_country.index,autopct="%1.2f",startangle=90)
plt.title("Count of age Greater than 18 by each country")
plt.show()

gender=a.groupby("Gender") ["Gender"].value_counts()
print(gender)

Device=a.groupby("Device") ["Device"].value_counts().plot(kind="bar")
print(Device)
plt.xlabel("Device")
plt.ylabel("Number of equipment")
plt.title("No. of equip vs device")
plt.show()

print(a["Plan Duration"].unique())
print(a.groupby("Plan Duration") ["Age"].median())

count_rev=a.groupby("Country") ["Monthly Revenue $"].sum().sort_values(ascending=False)
print(count_rev)
plt.show()

avg_rev_by_country=a.groupby("Country") ["Monthly Revenue $"].median()
print(avg_rev_by_country)

numerical_columns= ["Monthly Revenue $","Age"]
sns.pairplot(a[numerical_columns],diag_kind="kde")
plt.suptitle("Pariplot of monthly revenue and age",y=1.02)
plt.show()

plt.bar(subsc_sum.index,subsc_sum.values,color=["red","orange","green"])
plt.title("Subscribtion Type vs count")
plt.xlabel("Sunscribtion Type")
plt.ylabel("Count")
plt.show()

sns.histplot(a["Age"],bins=5,kde=True)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()