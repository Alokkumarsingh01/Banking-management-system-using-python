#write a function that print hello world

#def printhello():
    #body of function
#    print("hello world")

#printhello()

#function which tackes 2 numbers as input and return their sum 
#def add(n1=0,n2=0):
#   print("n1:",n1)
#    print("n2:",n2)
#    sum = n1+n2
#    return sum
#----------------------------------------------------------------------------------------------
#possitional arguments 

#print("the sum is ",add(2,3))

#------------------------------------------------------------------------------------------------
#keyword arguments and name arguments 

#print("the sum is ",add(n1=3,n2=2))
#-----------------------------------------------------------------------------------------------
#default arguments 

#print("the sum is ",add())


def addAllNumbers(*args):
    sum = 0
    for i in args:
        sum += i
    return sum
output = addAllNumbers(1,2,3,4,5)
print("the sum is", output) 

