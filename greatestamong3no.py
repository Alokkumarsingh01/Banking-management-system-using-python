#greatest between 3 numbers

a = int (input("enter the first number:"))
b = int (input("enter the second number:"))
c = int (input("enter third number:"))

#if a>b and a>c:
 #   print("a is a greatest")
#elif b>a and b>c:
 #   print("b is greatest")
#else:
#    print("c is greatest")


#using nested if-else sattement
if a>b:
    if a>c:
        print("a is greatest number",a)
    else:
        print("c is a greatest number",c)    
else:
    if b>c:
        print("b is a greatest number",b)
    else:
        print("c is greatest", c) 
           


