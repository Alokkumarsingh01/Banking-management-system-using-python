 #writing a function for calculating sum from 1 to n

def sumOneToN(n):
       sum = 0
       for i in range(1,n+1):
              sum+=i 
       return sum

n = int(input("enter the number of n:"))

#we will call are function 
output = sumOneToN(n)

print("sum of all numbers",output)  

n1 = int(input("enter the number of n:"))

output1 = sumOneToN(n1)

print("sum of all numbers",output1)  