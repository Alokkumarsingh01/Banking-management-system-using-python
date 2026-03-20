def addAllNumbers(*args):
    sum = 0
    for i in args:
        sum += i
    return sum
output = addAllNumbers(2,3,4,5)
print("the sum is", output) 


def studentInfo(**kwargs):
    for x,y in kwargs.items():
        print(x,"is",y)

studentInfo(name="alok",age=20,city="delhi")        
studentInfo(name="krish",age=19,city="delhi")



