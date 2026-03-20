def power_a_b(a,b):
#    base case
    if b==0:
      return 1
   
#recursive case 
        

    ans = a * power_a_b(a,b-1)
    return ans

a = int(input("Enter the a:-"))
b = int(input("Enter the b:-"))
print(power_a_b(a,b))









