#=================================CHAPTER FIRST==============================================

#datatype:- five types of data type in python.
# 1.numeric datatype
# 2.dictionary datatype 
# 3.boolean datatype
# 4.set datatype
# 5.sequence datatype

#==============================================================================================

#NUMERIC DATATYPE------------>
# 1.int(100,-5,276)
# 2.float(2.3,-3.4)
# 3.complex(1+2j , 60+250j)

#==============================================================================================

#DICTIONARY DATATYPE---------->
#     key value pairs
#               student{
#                       "name":xyz
#                       "total no.":123
#                       }

#==============================================================================================

#TEXT DATATYPE--------------->
# 1.string->" " OR ' '
#example("data" and 'name')

#==============================================================================================

#BOOLEAN DATATYPE------------>
# 1.boolean values-> True And False 

#=============================================================================================

#SET DATATYPE---------------->
#        unordered collection of unique items.
#         
#         fruits={"apple","banana","mango"}
#
#=============================================================================================

#SEQUENCE DATATYPE
# 1.String
# 2.List----->sequence of integers[1,2,3,4,5] OR Strings ["alok","krish","akash"]
# 3.Tuple---->collection of items (1,2,3,4)

#==============================================================================================

#NONE--------------> Null value

#==============================================================================================

#ASCII AND UNICODE VALUES---->

#ASCII => american standard code for information interchange
#       represent character as numeric code

#--------------CAPITAl CHARACTER-------------
#       A-Z =>65-90
#       B-66
#       C-67
#       D-68
#       E-69
#       .
#       .
#       .
#       .
#       .
#       .
#       Z-90
#-------------SMALL CHARACTER-----------------
#       a-z =>97-122
#       b-98
#       c-99
#       d-100
#       e-101
#       .
#       .
#       .
#       .
#       . 
#       .
#       z-122
#-------------DIGIT NUMERIC VALUE--------------
#        0-9 =>48-57
#        1-49
#        2-50
#        3-51
#        4-52
#        5-53
#        6-54
#        7-55
#        8-56
#        9-57
#-------------SPACE NUMERIC VALUE---------------
#
#       SPACE ASCII VALUE----> 32
#
#==============================================================================================
# DIRECT FIND THE ASCII VALUE FUNCTION ======> ord() function
# CHARACTER FOR THE ASCII VALUE==============> chr() function
# 
# 
# 
#==============================================================================================        
# TAKING INPUT 
#   Example:- name = input("enter your name:")
#                      |
#                      it is always captured the string.
# =============================================================================================
#
# TYPE CASTING----> type casting will be converting onr datatype to another.
#  
# input the integer type value---------> rollno = int(input())
#          
# 
#=============================================================================================
#----------------------OPERATOR IN PYTHON---------------------
# 1.Arithmetic operator{+,-,*,/,%,**,//}
# 2.Assignment operator
# 3.Comparision operator
# 4.Logical operator
# 5.Identity operator
# 6.Membership operator
# 7.Bitwise operator
# 
# --------------------ARITHMETIC OPERATOR-------------------------
# 
# + =>ADDITION
# - =>SUBTRACTION
# * =>MULTIPLICATION
# / =>DIVISION
# % =>MODULUS===============>this returns in remainder(n1%n2    &&  5%2=>1)
# ** =>EXPONENTIATION=======>find the power of value(n1**n2=>n1|n2)
# // =>FLOOR DIVISION=======>return nearest whole number(4/3=>1.3333 && 4//3=>1)
# 
# -------------------ASSIGNMENT OPERATOR---------------------------
# 1. =               {COPPY N1=N2}
# 2. +=              {N2+=N1->N2=N2+N1}
# 3. -=              {N2-=N1->N2=N2-N1}   
# 4. *=              {N2*=N1->N2=N2*N1}
# 5. /=              {N2/=N1->N2=N2/N1}
# 6. %=              {N2%=N1->N2=N2%N1}
# 7. //=             {N2//=N1->N2=N2//N1}
# 8. **=             {N2**=N1->N2=N2**N1} 
# 9. &=              {N2&=N1->N2=N2&N1}
# 10. |=             {N2|=N1->N2=N2|N1}
# 11. ^=             {N2^=N1->N2=N2^N1}
# 12. >>=            {N2>>=N1->N2=N2>>N1}
# 13. <<=            {N2<<=N1->N2=N2<<N1}
# 
# =============================================================================================
#
# --------------------COMPARISION OPERATOR-----------------------
# 1.==   ==>Euqal
# 2.!=   ==>Not equal
# 3.>    ==>greater than
# 4.<    ==>less than
# 5.>=   ==>greater than or equal to
# 6.<=   ==>less than or equal to
# 
#===============================================================================================
# --------------------------LOGICAL OPERATOR-------------------------
# 1.AND =======>returns true if both statement are true
#                 True and True
#                       |
#                      True
# 
# 2.OR ========>returns true if one of the statement is true
#                   True and False             False and False
#                         |               OR          |
#                        True                       False
#  
# 3.NOT =======>reverse the result,result false if the result is true
#                   not(1>0)                    
#                        | 
#                       this is will be true convert in to false     
# 
# =============================================================================================
# --------------------------Identity operator------------------------
# IS ============>returns true if both variable are same object
# IS NOT ========>returns true if both variables are not the same object
# 
# =============================================================================================
# -------------------------MEMBERSHIP OPERATOR-----------------------
# IN ===============>returns true if a sequence with the specified value
#                    is present in the object.
# NOT IN ===========>returns true if a sequence with the specified value
#                    is not present in the object.
#==============================================================================================
# -------------------------BITWISE OPERATOR--------------------------
#                  decimal no.              binary no.
#                       0                      0
#                       1                      1
#                       2                      10
#
# 1.& ====>AND
# 2.| ====>OR
# 3.^ ====>XOR
# 4.~ ====>NOT
# 5.<< ===>Zero fill left shift
# 6.>> ===>signed right shift  
#===============================================================================================
#-----------------------------OPERATOR PRECEDENCE-----------------------
# operator precedence folow the BODMAS rule |1.()----------------highest precedence
# B=======>()                               |2.**
# O=======>() open                          |3./,//,%
# D=======>/ (division)                     |4.*
# M=======>* (multiplication)               |5.+,-
# A=======>+ (addition)                     |6.bitwise shift - >>,<<
# S=======>- (substract)                    |7.&,|,^
#                                           |8.comparision- ==,!=,>,<
#                                           |9.logical operator and,or,not----lowest precedence
# 
# Example:-3+2**4/2*5-8//2
#          3+16/2*5-8//2 
#          3+8*5-4
#          3+40-4
#          43-4=39 
# ==============================================================================================
# -----------------------Functions-------------------
# type():-uesd to find the datatype of a variable
# 
# typecasting:-converting one datatype to another 
#             Example:-int("123")=====>123
#                      float("12.3")==>12.3
#                      str(123)=======>"123"
#                      int(14.3)======>14    
# 
# =================================CHAPTER TWO=================================================
#---------------------------IF-ELSE---------------------------------------
# 
#  1.CONDITIONAL STATEMENT
# 2.LOOP STATEMENT
# 
# **CONTROL STATEMENT:-they allow us to control the flow of a program
#  
# CONDITIONAL STATEMENT:-
# if,if-else            
#           example:-if raining==True:
#                        print("taking umbrella")
#                    else
#                        print("don't take umbrella")
# 
#if condition :
#       // statement 1 
# else condition:
#      // statement 2
#  
# Elif:- this is same as the else if 
# =============================================================================================
#----------------MULTIPLE CONDITION USING 'AND' AND 'OR'------------------------
#  
# This is a logical operaters they help us in combining the result of two condition
# 
# ALOK MARKS
#              eng-marks                      math-marks
# 1.english marks and math marks both should be > 80 fo a grade.this is use 'AND' 
# 2.if any of marks < 80. this is use 'OR'  
#
# =============================================================================================
# --------------------------NESTED IF-ELSE-----------------------------------------
#nested if-else:-nested if-else meaning is if-else and under the one more if-else 
# 
# if n1>n2:------------->this is a parent loop 
# 
#    if n1>n3:---------->this is a child loop 
#  
#    else:
#
#else:
#     if n2>n3:
#     
#     else:
# ==============================================================================================
# --------------------------MATCH CASE----------------------------
# syntax:-
#          match x:
#             case 1: statement 1
#             case 2: statement 2
#             case 3: statement 3
#             case 4: statement 4
#               .
#               .
#               .
#               .
#               .
#             case n: statement n
# =============================================================================================
# --------------------TERNARY OPERATOR-------------------
# example:-     variable = value 1 if condition else value 2 
# 
# umbrella = "yes" if raining==true else "no"
#                    OR----
# umbrella = "yes" if raining else "no"
# ==============================================================================================
# ---------------------------FOR LOOP----------------------------------
# 
# Loops:-it helps us to do the same task repeat many times.
#  
# 1.For loop
# 2.While loop 
# 
# for i in range (1,10)
# code------
#
#range(starting point,stoping point,step=2)
# range function increase i by one step
#
#strating point :-initialise the value 
# stoping point :-termination condition 
# step:-updating looping variable
#  
# i= i is a looping variable
# 
# for loop how its work on the program:-------
# 1.initialise 
# 2. termination and condition are meet or not 
# 3. task execution and update looping variable
#  
# i:- i is collect the starting point 0.
# 
#----------------------------------WHILE LOOP---------------------------------
#
# while loop:-1.not idea on no. of itration that is in while loop. 
#             2.it runs till a condition is true.
#             3.in while loop before every itration it checks if condition is till true.
# 
# syntax:-----------------
# i=0
# whilei<10:{condition}{condition false are i=11}
# code------
# i+=1
#============================================================================================== 
# -------------------------------NESTED LOOP--------------------------------------
# 
#     Example:- for _ in range(n):{this is a parent loop}
#                      for _ in range(n):{this is a child loop}pattern
# 
#============================================================================================== 
# ------------------------COLLECTION OF PYTHON--------------------------------------
# 1.List
# 2.Tuple
# 3.Set
# 4.Dictionary
# 
# Definstion:------------
# 
# List:-These allow us to store multiple items in a single variable.
# 
# example:- fruits =["apple","banana","cherry"]
#          index value{  0  ,   1   ,    2   }-------zero indexing value     
#list items---------------- 
#1.indexed------>this is a zero base indexing  
#2.ordered------>this is follow the orderwise value 
#3.mutable------>this is easy to update the value of list------fruit[1]="mango"
#4.duplicates allowed----->any duplicate value are allow to the list
#5.any datatype----------->any datatype value are store the list
#                              exaple--list[1,2,3,4,5]
#                                      list[1.1,1.2,1.3,1.4]
# 
#6.mix of different data types-----> 
# 
# find the second fruit name in index---->fruit[2]=cherry
# 
# --------------------Accessing items of a list---------------------------
# 
# 
# list=[10,20,30,40]
# accesess the 30------->list[2]
# 
# 1. indexing
# 2. negative indexing------->we are looking for right to left this is cauld a negative indexing 
#
# access the 30 using negative indexing----->list[-2]
# 
# 3. range of indexes------>find the range of the index and ending value are not exclusive. 
#
#example:-   list[starting point : ending point]
#                 {inclusive}       {exclusive}
#                list[1:3] = [20,30]
# 4. rangee of negative indexes------>find the range of negative index  
# 
#example:-       list[-3:-1] = [20,30]              
# 
# ---------------------ADDING ELEMENTS TO A LIST------------------------------------------
# 1.Append():-adds items to the end of the list.
#               list=[10,20,30,40]
#               list.append(50)
#         answer------>[10,20,30,40,50]---add element end of the list
# 
# 2.Insert():-insert function is used to the insert the element on particular index.
# 
#example:-    list=[10,20,30,40,50] 
#                list.insert(2,60) 
#      answer:----[10,20,60,30,40,50]
# 
# 3.Extend():-extend function is use to the we want to append another list 
#             to the end of the current list. 
#                list2=[100,200]
#                list.extend(list2)  
#     answer:-----[10,20,30,40,100,200]
#------------------------REMOVING ELEMENT TO THE LIST----------------------------------------- 
# 1.remove():-remove specified items
#                  list=[10,20,30,40]
#                  list.remove(20)
#       answer:----[10,30,40]
# 
# pop():-remove items at given index or else last item
#          list=[10,20,30,40]
#          list.pop(1) 
# answer:---[10,30,40]
# 
#           list = [10,20,30,40]
#           list.pop()--------blank function remove the last element 
#answer:----[10,20,30]
#------------------------CHANGE ITEMS IN A LIST------------------------------------------- 
# 1.At an index:-   
# 
#                    list=[10,20,30,40]
#                    list[1]=40
#           answer:----[10,40,30]------20 is replace 40
# 
#change the multiple element--------------> 
#
# list = [10,20,30,40]
# list[1:3]=[50,60]
# answer==>[10,50,60,40]   
# ------------------------SORTING A LIST--------------------------------------------------
# 
# list sorting:----bydefault sort the list in ascending order  
#  
# list = [10,30,60,50,40]
#        list.sort()
# answer---[10,30,40,50,60]
# 
# Descending:- sort the list in dscending order
# 
#           list = [10,30,40,60,50] 
#            list.sort(reverse="true")
#   answer----[60,50,40,30,10]         
#----------------OR---------------------------      
#            list = [10,30,50,40,60]
#            list.reverse()  
#   answer----[60,50,40,30,10]       
# 
# -------------------------LIST COMPREHENSION-----------------------------
# 
# List comprehension:-when we want to make a new list from items of an existing list.
# 
# list=[40,20,30,10]
#   for i in list:
#   if i>25
#     newlist.aapend(i)
#-----------------OR---------------
#       newlist = i for in list if i>25
# 
# -----------------------------NESTED LIST-------------------------------
# 
#nested list:------ 
#                  example:-list = [10,20,[30,40],50]
#                            list[2] = [30,40] 
#                            list[2][0] = 30
#===============================================================================================
# -------------------------------------TUPLE--------------------------------------------------
# Tuple:-used to store multiple values in a variable.
#         Example:- colours = ("blue","red","white")
# 
# -----------------------POPERTIES OF TUPLE-----------------------------------------
# 1.Ordered:-tuple store the data in ordered wise 
# 2.Immutable:-tuple are not change the value. 
# 3.Duplicates:-duplicate value are allow to the tuple.
# 4.Any datatype:-mix of also different data type.
# 5.Mix of different datatype
# 
#-------------------------TUPLE VS LIST---------------------------------
# 
# 1.iterating through a 'tuple' is faster then a 'list'.
# 2.'list' are mutable whereas 'tuple' are immutable.
# 3.Tuple that contain immutable element can be used as a key for a dictionary.  
# 
# ==============================================================================================
# ---------------------------------------SETS--------------------------------------------------
# Sets:-sets is container for storing multiple values in variable 
# 
#                 Example:-  names = {"john","merry","dave"}
# -------------------------Sets items----------------------
#1.unordered:-this are unordered printing  for the items.
#2.immutable:-i can not update the existing value but can remove and aad.
#3.unindexed:-we can not access the items using indexing. 
#4.duplicate not allow
#5.any datatype
#6.mix of different datatype 
# ==============================================================================================
# -----------------------------DICTIONARY DATA TYPE---------------------------------------------
# Dictionary:-we can store the key value pairs.
#              Example:-phone dictionary
#                    (name)-------(phone no.)
#                     alok -------8076465921
#                     krish-------9267......
#                     akash-------8368......
# 
# note:-find the number in dictionary by using the name.
# 
# ---------------------------Creating the dictionary----------------------------------------
# 
# numbers = { "john":1234
#             "alok":5678
#             "archit":9101    }
# 
# 1.name is a keys
# 2.number is a values
# ------------------Dictionary items-------------------------------------------------------- 
# 1.Ordered:-this value are ordered wise 
# 2.Changeable:-these value are changeable the key value pairs
# 3.Unindexed:-these are unindexed and not access the indexed using index value 
# 4.Duplicate not allowed:-dup;icate value are not allowed in dictionary 
#                          and value are same but keys are unique in dictiomar.
# 5.Any datatype:-any daytatype are using the key and dictionary.
# =============================================================================================
# --------------------------------FUNCTION IN PYTHON--------------------------------------------
# what and why pytho:-they are blocks of reusable code that performs a specific task.
# 
# Example:-  input----------->function--------------->output
#              n-----------sum of all no. till n------------sum
# 
#---------------------------Types of function---------------------------------------------------
#1.Built-in:-built-in function is a allready create the system then 
#            user only use the built-in functiuon     
#2.User define:-user define finction this code the user 
#                          
# -----------------------------Crteating the function------------------------------------------ 
# 
#      (keyword)      (function name)      (parameters)
#         def         function_name       (parameters): 
# 
#         #satatement ----------------->body of statement
#          
#          return expression----------->function return 
# 
# ---------------------------Calling a function------------------------------------------------
# 
# Syntax:--------->
#            function_name(argument1  , argument2 , .........)
# ---------------------------Types of arguments------------------------------------------------
# 1.Default arguments 
# 2.Keyword arguments(named arguments)
# 3.Possitional arguments
# 4.Arbutrary arguments(variable-length arguments*args and **kwargs)
# 
#------------------------------Nested function----------------------------------------------
#nested function:-nested function is use to the create the multiple function 
#    
#Example:-def outer_function():
#             x = 1 # variable in the outer function #
#
#            def inner_function():
#                y = 2 # variable in the inner function
#                result = x+y
#                return result
#            return inner_function()
#            output = outer_function()
#            print(output)
#-------------------------------Pass by value--------------------------------------------------
# 
# Pass by value:-is for immutable object like(strings and integers and tuple etc.)
#                when passed to a function , a copy of the object is created
#                and assigned to a local variable in function if any change is need to them
#                in side function, do not effect the original variable outside function.
#
#          exaple:- def sum(x,y):
#                  
#                      a = 2 and b = 3
#                   sum(a,b)
#   
#---------------------------Pass by reference--------------------------------------------------  
# 
# Pass by reference:-we passed mutable object like(lists and dictionary etc.)
#                    a reference to actual object is passed to the function  
#                    changes inside the function will affect origional object
# 
#             Example:-def modifyList(lst):
#                          lst.append(4)
#                          lst = [4,5,6]
#                          print("Inside function:",lst)
#
#                        lst = [1,2,3]
#                        modifyList(lst)
#                        print("outside finction:",lst)   
# 
#------------------------------Built-in functions-----------------------------------------------------
# 
#built-in function:- built-in function is allready built in  a system. user not code the 
#                    built-in function
#                     
# 1.int()
# 2.bool()                  
# 3.sum()
# 4.min()
# 5.max()
# 6.etc 
#-----------------------------------Recursion--------------------------------------------------
# 
# what is recursion:-same task repeating the multiple time 
#                    example:- n task repeate the n-1 times 
# 
# 
#            example:-def recurse():
#                       ..........
#                         recurse()----------->call this function
#                        ......... 
#                         recurse()----------->recursive call this function
# 
# 
# def factorial(n):
#    if n==0:---------|
#                     |------>base case
#       return 1------|
#
#      ans = n*factorial(n-1)---recursive case
#     return ans                                   note:-factorial of zero this is called a '1'
# 
# work:--------
#      factorial(3)
#         n=3
#        ans= 3*factorial(2)
#   
#       fectorial(2)
#         n=2
#       ans= 2*factorial(1)
#       
#        factorial(1)
#          n=1      
#         ans = 1*factorial(0)
# 
# *the call stack and recursive calls        
# 
# stack:- stack is follow the lifo(last in first out )
#===============================================================================================
#------------------------------STRINGS---------------------------------------------
# 
#String:-------------
#1.sequance of character within ' '," ",or ''' '''
#2.string are type of immutable
#3.I can create new string by manipulating origional string 
# --------------------------------------------------------------------------------------
#Syntax:-
#        
#1.using single quote:-'Hello, world' 
#2.using double quotes:-"python is awesome."  
#3.using triple quotes:-'''string is python are super fun'''' 
#-------------------------------------------------------------------------------------------
#assigning multiline string to a variable---------------------------- 
# 
# paragraph:-''' my name is alok kumar singh.
#                I am 20 yars old.
#                i am doing BCA from ignou university.''''
# 
#----------------Array-like indexing in string---------------------------------------------- 
# 
# text = "hello world!"
#   
# print(text[0])  #output:-h
# print(text[4])  #output:-o
# print(text[-1]) #output:-!     -------> this is print the last character in a string 
# 
# note :- negative iondexing are allow to the strings. 
# 
#---------------------------------Slicing a string--------------------------------------------
# 
# slicing a string:-used in get a part of the string
# 
#Syntax:-
#    [start:end]
# 
# exaple:-  str ="abcdf"
#         str[2:4]-------output:-cd
#         str[2:5]-------output:-cde
# 
#slicing from the start--------------------------------------------------------------->
#  example:-  str= "abcdef"
#             str[ :3]-----------output:-abc   [satrting 3 character]
#             str[3: ]-----------output:-def   [last 3 character]
#            
# negative indexing------------------------------------------------------------------->
# 
#   example:-str ="abcdef"
#            str[-3: ]------------output:-def  [last 3 character using negative indexing]
# 
# 
# niote:-if you are not mention the staring point the by default imagine the 0
#-----------------------Modifying strings-----------------------------------------------------
# string functions:---------------------- 
# 1.upper():-it is use to the convert string is capital leter
# 2.lower():-it is use to the convert string is small leter
# 3.capitalize():-it is use to the only first word capital in a string 
# 4.strip():- it is use to the removing the whitespaces 
# 5.replace():-replace the old substring with new substring 'count' number of times 
#          
#            syntax:-string.replace(old_substring,new_substring,count)
# 
#  note:-if count is not given -all occurrences of old substring one replaced. 
# 
# 6.split():-this is used to split the string into a list of substring
#             
#                syntax:-string.split(sep,maxsplit)
#maxsplit:- How many times we want to split at the separator 
# 
# maxsplit by defauylt value:-no limit 
# example:- s = "apple banana mango"
#           s.split()
# 
# note:-by default separator = " "
# 
# 
# 7.format():-this is used to the insert vriable values in a string.
# 
# example:-  fruit1 = "mango"
#            fruit2 = "banana"
#           str = "i have fruits -{f1} and {f2}".format(f1 = fruit1 , f2 = fruit2)
# 
# 
# note:-{f1}and{f2} is a placeholder value 
#============================================================================================================== 
#-----------------------------------ESCAPE CHARACTER(special character)----------------------------------------
#
# special charaters that is used to represent some non-printable/reserved charater in string.
# 
#  Code                            Result
# \' ----------------------->Single quotes 
# \\ ----------------------->Backslash
# \n ----------------------->New line 
# \r ----------------------->Carriage return
# \t ----------------------->Tab
# \b ----------------------->Backspace
# \f ----------------------->Form feed
# \ooo --------------------->Octal value
# \xhh --------------------->Hex value
#============================================================================================================= 
# -----------------------------OBJECT ORIENTED PROGRAMMING IN PYTHON------------------------------------------
#
# OBJECT ORIENTED PROGRAMMING IN PYTHON:-is programming paradigm where the software design revolves 
#                                        arround obects/data rather then functions. 
# 
# HOW TO USE OOPS:------
#>it helps mimic real world entities and their intraction.
#>code re-usebility.
#>organisation and maintainability od code.
# 
#CLASSES:-
# 1.these are user define datatype.
# 2.classes are the blue print /template for an object.
#
#syntax to create a class:------
# 
# class className:
#      pass  
# object1 = className()
# 
# 
# OBJECTS:-
# 1.is an instance of the type class. 
# 2.they mimic realworld entities. 
#=============================================================================================================
#----------------------------------CLASS CONSTRUCTOR IN PYTHON------------------------------------------------
#CLASS CONSTRUCTOR:->this is a special function that gets invoked every time 
#                         an object is created for that class.
#
#
# 
# Attributes--------->2 types of attributes 
# 
# 1.class                           2.instance
#>this are define                   >are specific to a perticular
#inside the class                    intance for an object 
# 
#>all object intances 
# will have these attributes  
#==============================================================================================================
#---------------------------------------------ACCESS MODIFIERS------------------------------------------------
#ACCESS MODIFIERS:-the are comntrol the visiability access of class attributes and functions 
# 
# *three types of access modifiers------->
#1.public  
#2.protected 
#3.private 
# 
# note:-by default public modifiers.
#  
# 
# 
# 
# 
# 
# 
# 
# #





















































