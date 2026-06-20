import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

f=pd.read_csv("Diwali Sales Data.csv", encoding="latin1")
a=pd.DataFrame(f)  
a.reset_index(drop=True,inplace=True)                             
print(a.info())

a.drop_duplicates(inplace=True)
a.drop(columns=["Status","unnamed1"],inplace=True)
a.fillna(a["Amount"].mean(),inplace=True)
a["Amount"]=a["Amount"].astype(int)
print(a.info())

c=a.groupby("Gender") ["Marital_Status"].value_counts()
print(c)

d=a["Gender"].value_counts()
print(d)

plt.pie(c.values,labels=c.index, autopct="%1.2f")
plt.legend()
plt.show()

ax=sns.countplot(data=a,x="Age Group",hue="Gender")
for bars in ax.containers:
    ax.bar_label(bars)
plt.show()

e=a.groupby("State",as_index=False) ["Orders"].sum().sort_values(by="Orders", ascending=False).head(5)
print(e)
plt.figure(figsize=(5,5))
plt.bar(e["State"],e["Orders"])

plt.show()

ax=sns.countplot(data=a,x="Occupation")
for bars in ax.containers:
    ax.bar_label(bars)
plt.show() 