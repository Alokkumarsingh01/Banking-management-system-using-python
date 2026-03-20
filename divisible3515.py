num = int (input("enter a positive number:"))

if num % 15 ==0:
    print("this number is divisible by 15")
else:    
    if num % 3 ==0 or num % 5 ==0:
        print(" this number is not dividsible by 15 but divisible by 3 and 5")
    else:
        print("the number is not divisible by 3 and 5")
            


