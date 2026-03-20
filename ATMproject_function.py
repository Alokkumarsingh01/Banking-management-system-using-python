def check_balance(balance):
    print("your current balance is:",balance)

def deposit(balance):
    amount = float(input("Enter the amount to deposit:-"))
    balance = balance + amount
    print("Money deposit successfully........")
    print("Update balance:-",balance)
    return balance

def withdraw(balance):

    amount = float(input("Enter the amount to withdraw:-"))

    if amount>balance:
        print("Oops insufficiant balance!!!!!!!!!!!!")
    else:
        balance = balance - amount
        print("Please collect your cash.")
        print("Update balance",balance)
    return balance


def atm():
    balance = 1000

    while True:
        print("\n-------------ATM MENU-----------------")
        print("1. check balance")
        print("2. Money deposit")
        print("3. Money withdraw")
        print("4. Exit")

        choice = input("Enter your choice:-")

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            balance = deposit(balance)
        elif choice == "3":
            balance = withdraw(balance)
        elif choice == "4":
            print("Thank you for using ATM..............")
            break    
        else:
            print("Enter invalid number!!!!!!please try again")


atm()




















