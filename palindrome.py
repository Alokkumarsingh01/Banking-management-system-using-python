#write a program to find the palindrome string using function?


def check_palindrome(str):
    #cleaning the string 
    clean_str = (str.replace(" ","")).lower()

    reverse_str = clean_str[::-1]
    return clean_str == reverse_str


str = input("Enter a string:-")
if check_palindrome(str):
    print("it is palindrome.......")
else :
    print("it is not palindrome......")





