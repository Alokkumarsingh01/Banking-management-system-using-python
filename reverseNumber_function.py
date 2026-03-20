def reverse_number(n):
    reverse =0
    while n>0:
        digit = n % 10
        reverse = reverse * 10 + digit  
        n//=10
    return reverse     

num = int(input("Enter the number"))
print("reverse number",reverse_number(num))













