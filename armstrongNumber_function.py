def armstrong(n):
    order = len(str(n))
    temp = n 
    total = 0

    while temp>0:
       digit = temp % 10  
       total +=digit**order
       temp//=10

    return total == n

start = int (input("Enter string number"))
end = int (input("Enter ending number"))

print("Armstrong number between",start,"and",end,"are:")

for num in range(start,end+1):
    if armstrong(num):
        print(num,end="")






