#creating the tuple:-

colour = ("red","green","yellow")    # thios is a packing tuple

#----------------------------------------------------------------------------------------------
#creating the tuple in 1 item

#Fruit = ("apple",)  :-this is using in the coma of the tuple.
#-----OR----------

Fruit = tuple(("apple"))  #:-this is without using the coma of the tuple.


#outer() in apple using the constructor and inner() in apple using to define the tuple.

#note:-creating the tuple in a 1 items then must be wirte the coma(,) end of the item.
#  if you are not wirte the coma then system understand the string.
#--------------------------------------------------------------------------------------------------


#checkig the type of tuple
print(type(Fruit))

#checking the length of the tuple

print(len(colour))

#accesing items in tuple:-

print(colour[1]) # this is also possitive indexing

print(colour[-1]) # this is also negative indexing 

#print the range of the tuple:-
print(colour[1:3])  #this is a positive range indexing 
print(colour[-2:])  #this is a negative range indexing

# check if an item exists in tuple

if "green" in colour:
      print("This is part of tuple")


# traverse the tuple:--------------------------------> 

#for i in colour:
#      print(i)

# concatinate 2 tuple:---------------------------------->

#more_colour = ("blue","white")

#colour = colour  +  more_colour
#print(colour)

#unpacking a tuple:-------------------------------------->

colour1,colour2,colour3 = colour
print(colour1,colour2,colour3)
