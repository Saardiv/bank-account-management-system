def title():
    print("========= BANK ACCOUNT MANAGEMENT SYSTEM ==========")
title()
num=int(input("How many account holders:"))
def account_details(name,balance):
    print("Account Holder:",name)
    print("Balance:",balance)
    
    if balance>=10000:
        print("Premium Account")
    else:
        print("Normal Account")
    print("Account ID:",name[0],end="")
    print(balance,end="")
    print(name[-1])

accounts=[]
prem=0
norm=0

for i in range(num):
    account={}
    name=input("Account Holder Name:")
    balance=int(input("Balance:"))
    account["name"]=name
    account["balance"]=balance
    if balance>=10000:
        prem+=1
    else:
        norm+=1
    
    accounts.append(account)
    
    account_details(name,balance)

print("Premium Accounts:",prem)
print("Normal Aaccounts:",norm)

highest=accounts[0]["balance"]

for account in accounts:
    if account["balance"]>highest:
        highest=account["balance"]
print("Highest Balance:",highest)
for account in accounts:
    if account["balance"]==highest:
        print("Name:",account["name"],"           (Richest Person)")
        print("Highest Balance:",highest)
    
search=input("Enter account holder name:")
found=False
for account in accounts:
    if search==account["name"]:
        print("Name:",account["name"])
        print("Balance:",account["balance"])
        if account["balance"]>=10000:
            print("Account Status: Premium Account")
        else:
            print("Account Status: Normal Account")
        print("Account ID:",account["name"][0],end="")
        print(account["balance"],end="")
        print(account["name"][-1])
        
        found=True
if not found:
    print("Account Not Found")
def bank():
    print("========== All account status ============")
bank()
for i in range(num):
    print(accounts[i]["name"],"->",accounts[i]["balance"])
print("Premium Accounts:",prem)
print("Normal Accounts:",norm)
for account in accounts:
    if account["balance"]==highest:
        print("Highest Balance Holder:",account["name"])



    
        

    
    
