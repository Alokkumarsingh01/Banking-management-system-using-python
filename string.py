#creating a string

name1 = 'alok kumar'

name2 = "alok kumar"

name3 = '''my name is alok kumar singh. 
I am 20 yars old.
I am doing BCA from ignou university.'''


#print(name1)
#print(name2)
#print(name3)

#print(type(name1))
#print(type(name2))
#print(type(name3))

#-----------------------------------------------------------------------------------------------
#indexing in a string 


#print(name1[0])
#print(name2[3])
#print(name3[-1])

#----------------------------------------------------------------------------------------------
#Find the length of the string

#print(len(name1))
#print(len(name2))
#print(len(name3))

#----------------------------------------------------------------------------------------------
#Find a char/substring in a strinng

#print(name1.find('o'))
#----------------------
#print(name1.find('kumar')) #--------->This is a substring.This is return the index according to
#                                     first charater.                     
#find():- only find the first occurrence value in a string 

#note:- find() you return the value in -1 then you will understand this character are 
#       not pressent in your string

#-----------------------------------------------------------------------------------------------
#slicing in string

#nume1:-    a l o k   k u m a r
#           0 1 2 3 4 5 6 7 8 9

#print(name1[5:8])# normal indexing

print(name1[-5: ])  #negative indexing

