# creating a dictionary.

#phone = {
#        "alok" : 8076465921,
#        "krish" : 9267918185,
#        "akash" : 8368397232
#}
#------------------------------------------------------------------------------------------
#printing the dictionary.
#print(phone)
#--------------------------------------------------------------------------------------------

#cheking type of dictionary

#print(type(phone))
#---------------------------------------------------------------------------------------------

#cheking length of the dictionary 

#print(len(phone))
#----------------------------------------------------------------------------------------------

#access items of dictionary

#print(phone["akash"])
#print(phone.get("alok"))
#print(phone.keys())

#---------------------------------------------------------------------------------------------
#update value in dictionary

#phone["alok"] = 1234567890
#print(phone)
#---------------------------------------------------------------------------------------------

#add elements on dictionary

#phone["karan"] = 9310467109
#print(phone)

#----------------------------------------------------------------------------------------------
#add another dictionary
#more_phone ={
#    "karan" : 9310467109
#}
#phone.update(more_phone)
#print(phone)

#-----------------------------------------------------------------------------------------------
#remove the elements in a dictionary
#phone.pop("alok") #this will remove the particular item.
#print(phone)

#phone.popitem() #this will tremove the last added item.
#print(phone)

#phone.clear() #this will empty the dictionary and clear the all items 
#print(phone)


#----------------------------------------------------------------------------------------------
#printing the elements of a dictionary

#for x in phone:
#    print(phone[x]) # this is printing the all values




#for x in phone.items(): # this function will be printing the as it is items 
#    print(x)




#for x,y in phone.items():  
#    print(x,y) #x are printing the keys and y are printing the values 

#---------------------------------------------------------------------------------------------

# printing the nested dictionary

phone ={
    "area1" : {
        "x":0,
        "y":1,
        "z":2
    },
    "area2" : {
        "a":3,
        "b":4,
        "c":5
    }
}
print(phone["area1"]["y"])
print(phone["area2"]["c"])
