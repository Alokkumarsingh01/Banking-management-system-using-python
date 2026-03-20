def factorial(n):

#    base case:
    if n==0:
          return 1
# recursive function
    ans = n * factorial(n-1) 
    return ans


n = int(input("Enter the n:-"))

print(factorial(n))





