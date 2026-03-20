#  create the calculator using match case ----------------------

num1 = int (input("enter the firts number:"))
num2 = int (input("enter the second number:"))


print("one-------------------- for addition")
print("two----------------- for subtraction")
print("three------------ for multiplication")
print("four------------------- for division")
print("five----------------- for modulation")
print("six-------------- for floor division")
print("seven------------------ for exponent")
print("eight---------- for exit the program")
print("nine--- for enter the valid operator")


operator = input("enter the operator:")


match operator:
    case "1": 
        print("sum of two numbers========num1+num2:-",num1 + num2)
    case "2":    
        print("subtract the two numbers=====num1-num2:-",num1 - num2)
    case "3":
        print("multiply two numbers======num1*num2:-",num1 * num2)
    case "4":
        print("divide teo numbers========num1/num2:-",num1 / num2)
    case "5":
        print("modulas of two numbers========num1%num2:-",num1 % num2)
    case "6":
        print("floor division of the two numbers=====num1//num2:-", num1 // num2)
    case "7":
        print("exponent of the two numbers======num1**num2:-",num1 ** num2)            
    case "8":
        print("exit the program")        
    case "9":
        print("enter the valid operator")





