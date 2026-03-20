#pass by reference 


def modifyList(lst):
    #lst.append(4)
    lst = [4,5,6]
    print("Inside function:",lst)

lst = [1,2,3]
modifyList(lst)
print("outside finction:",lst)    



















