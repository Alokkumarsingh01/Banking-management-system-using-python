def palindrome(n):
    original = n
    reverse = 0
    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit 
        n //= 10
    return original == reverse 

num = int(input("Enter the number:-"))
if palindrome(num):
    print("this is palindrome number")
else:
    print("this is not palindrome number")













