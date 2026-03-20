def create_accont():
    print("\n-------------CREATE ACCOUNT--------------")
    name = input("Enter account holder name: ")
    acc_number = input("Enter account number:")
    balance = float(input("Enter initial deposit amount:"))
    print("Account creating successfully...........")
    return name,acc_number,balance

def check_balance(name,acc_number,balance):
    print("\n---------------ACCOUNT DETAILS-------------------")
    print("Accont holder name:",name)
    print("Account number:",acc_number)
    print("current balance:",balance)

def deposit_money(balance):
    amount = float(input("Enter the amount to deposit:"))
    if amount>0:
        balance = balance + amount
        print("Money deposit successfully............")
    else:
        print("invalid amount!!!")    
    return balance

def withdraw_money(balance):
    amount = float(input("Enter the ammount to withdraw:"))
    if amount>balance:
        print("Insufficiant balance!!!!!!")
    else:     
        balance = balance - amount
        print("Money withdraw are successfully..............")
    return balance
           
def banking_system():

   name=""
   acc_number=""
   balance=""
   account_create = False

while True:
    print("\n----------BANK MENU------------")
    print("1. create account")
    print("2. check balance:")
    print("3. Deposit money:")
    print("4. Whithdraw money:")
    print("5. Exit")

    choice =int(input("Enter your choice:- "))

    if choice == 1:
        name, acc_number,balance = create_accont()
        account_create = True    

    elif choice == 2:
        if account_create:
          check_balance(name,acc_number,balance)
        else:
          print("create account first!!!") 

    elif choice == 3:
        if account_create:
           balance = deposit_money(balance)  
        else:
            print("create account first!!!!!!!")   
    
    elif choice == 4:
      if account_create:
        balance = withdraw_money(balance)
      else:    
        print("account create first!!!!!!")

    elif choice == 5:
       print("thank you for using our banking system......") 
       break   
    else:
        print("Opps invalid choice!!!!!!!!!!!! please try again")

banking_system()



















