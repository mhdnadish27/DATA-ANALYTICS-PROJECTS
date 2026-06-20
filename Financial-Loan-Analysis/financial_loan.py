#FINANCIAL LOAN

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

fd=pd.read_excel("financial_loan.xlsx")
a=pd.DataFrame(fd)

print(a.head(3))
print(a.info())
print(a.describe())
print(a.isna().sum())

a["emp_title"]=a["emp_title"].fillna(">1year")
print(a.isna().sum())

total_appplicants=a["id"].count()
print("Total Loan applicants : ",total_appplicants)

print(a["purpose"].unique())

b=a["verification_status"].value_counts()
print(b)

c=a.groupby("purpose") ["int_rate"].sum().sort_values(ascending=False)
print(c)

total_fund=a["loan_amount"].sum()
print(f"Total loan Amount :",total_fund)
total_amount=a["total_payment"].sum()
print(f"Toal Amount Recieved :",total_amount)

avg_intst=a["int_rate"].mean()*100
print("Average intrst Rate :{:.2f}%".format(avg_intst))

print(a["loan_status"].value_counts())
print("Good Loan=Current+Fully Paid")
print("Bad Loan=Charged Off")

b=a["verification_status"].value_counts()
print(b)
plt.pie(b.values,labels=b.index,autopct="%1.2f%%",startangle=90)
plt.legend()
plt.show()

state_funding= a.groupby("address_state") ["loan_amount"].sum().sort_values(ascending=True)
state_funding_thousands=state_funding/1000
plt.figure(figsize=(10,8))
bars=plt.barh(state_funding_thousands.index,state_funding_thousands.values)

for bar in bars:
    width = bar.get_width()
    plt.text(width + 10, bar.get_y() + bar.get_height() / 2,
             f"{width:,.0f}K" , va="center", fontsize=9)
    
plt.xlabel("Funded amt")
plt.ylabel("State")
plt.title("Total funded amt by state")    
plt.show()  