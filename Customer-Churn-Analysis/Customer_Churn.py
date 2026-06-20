import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

fd=pd.read_csv("Customer Churn.csv")
a=pd.DataFrame(fd)
print(a.head())
print(a.info())
print(a.isna().sum())
print(a.describe())
print(a.duplicated().sum())
print("___________")
a["TotalCharges"] = pd.to_numeric(a["TotalCharges"], errors="coerce")

gender_count=a.groupby("gender") ["gender"].value_counts()
print(gender_count)

gender_count_snr=a.groupby("gender") ["SeniorCitizen"].value_counts()
print(gender_count_snr)

print(a["InternetService"].unique())
intrnt_service=a.groupby("InternetService") ["InternetService"].value_counts()
print(intrnt_service)

a["YearlyCharges"]=a["MonthlyCharges"]*12
print(a.head(5))
print(a.info())

contrct_count=a.groupby("Contract") ["InternetService"].value_counts()
print(contrct_count)

paymnt_mthd=a.groupby("PaymentMethod") ["MonthlyCharges"].sum()
print(paymnt_mthd)

#EDA

#1
ax=sns.countplot(x="Churn",data=a)
ax.bar_label(ax.containers[0])
plt.show()
#2
bx=a.groupby("Churn") ["Churn"].value_counts() 
print(bx)
plt.pie(bx.values,labels=bx.index,startangle=90,autopct="%1.2f")
plt.title("Percentage Churn vs count")
plt.legend()
plt.show()
#3
import matplotlib.pyplot as plt

counts = a.groupby(["gender", "SeniorCitizen"]).size().unstack()

fig, axes = plt.subplots(1, 2, figsize=(10, 5))

# Female plot
axes[0].bar(counts.columns, counts.loc["Female"])
axes[0].set_title("Female")
axes[0].set_xlabel("SeniorCitizen")
axes[0].set_ylabel("Count")

# Male plot
axes[1].bar(counts.columns, counts.loc["Male"])
axes[1].set_title("Male")
axes[1].set_xlabel("SeniorCitizen")
axes[1].set_ylabel("Count")

plt.tight_layout()
plt.show()

#4
sns.histplot(x="tenure",data=a,bins=50,hue="Churn")
plt.title("tenure vs churn")
plt.show()

#5
counts = a.groupby(["Contract", "InternetService"]).size().unstack()

plt.figure(figsize=(10,6))
counts.plot(kind="bar")

plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")
plt.title("Internet Service Distribution by Contract Type")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

#6
fig, axes = plt.subplots(1, 3, figsize=(15,5))

contracts = counts.index

for i, contract in enumerate(contracts):
    axes[i].bar(counts.columns, counts.loc[contract])
    axes[i].set_title(contract)
    axes[i].set_xlabel("Internet Service")
    axes[i].set_ylabel("Count")

plt.tight_layout()
plt.show()

#7
import matplotlib.pyplot as plt
import seaborn as sns

columns = [
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection"
]

fig, axes = plt.subplots(2, 3, figsize=(18, 10))

for i, col in enumerate(columns):
    row = i // 3
    col_pos = i % 3
    
    sns.countplot(data=a, x=col, ax=axes[row, col_pos],hue=a["Churn"])
    axes[row, col_pos].set_title(f"{col} Distribution")
    axes[row, col_pos].set_xlabel(col)
    axes[row, col_pos].set_ylabel("Count")
    axes[row, col_pos].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()