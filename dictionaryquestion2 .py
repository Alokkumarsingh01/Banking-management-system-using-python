#given a string and a number N ,we need to mirror the character from the N-th position 
# up to the length of the string in alphabetical order in mirror operation ,we change 'a' to 'z'
# ,'b' to 'y' and so on ?

#input : N=3

#        paradox     
#ouput: paizwlc 


input_string = input("enter the string:")

n = int(input("enter n:"))

#creating the dictionary for mirrior operation.

alphabets ="abcdefghijklmnopqrstuvwxyz"
reverse_alphabets = alphabets[::-1]


dic1 = dict (zip(alphabets,reverse_alphabets))


#finding the part of string on which we will do mirror operation 

prefix = input_string[0:n-1]
suffix = input_string[n-1:]

#finding the mirror string 

mirror = ""

for i in range (0,len(suffix)):
    mirror = mirror + dic1[suffix[i]]

#creating the final string 
    
res = prefix + mirror
print("the result is:",res)
