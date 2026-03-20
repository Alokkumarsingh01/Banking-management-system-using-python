def calculator():
    print("----------SIMPLE CALCULATOR--------------")
    print("1. addition")
    print("2. substaction")
    print("3. multiplication")
    print("4. division")
    print("5. Exit")

    choice = input("Enter the choice:-")

    if choice =="5":
        print("Calculator closed.........")
        return
    
    num1 = float(input("Enter the first number:-"))
    num2 = float(input("Enter the second number:-"))
    if choice == "1":
       print("Result",num1+num2)
    elif choice == "2":
        print("Result",num1-num2)
    elif choice == "3":
        print("Result",num1*num2)  
    elif choice == "4":
        if num2 == 0:
            print("NOt divisible by zero")
        else:
            print("Result",num1/num2)
    else:
        print("Invalid input!!!!!!!")
  
    calculator()

calculator()


