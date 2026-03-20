#Given a list in python and provided the index of the elements write a program to swap the
# two elements in the list?
# 

n = int (input("Enter the size of list:-"))

list = []
for _ in range(n):
    num = int(input())
    list.append(num)

idx1 = int(input("Enter the first index1:-"))    
idx2 = int(input("Enter the first index2:-"))
#before swapping:---------------------------
print(list)
temp = list [idx1]

#after swapping:------------------------------
list [idx1] =list [idx2]
list [idx2] = temp
print(list)