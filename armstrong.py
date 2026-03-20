num = int(input("Enter the number:-"))
sum = 0
temp = num
while temp>0:
    digit = temp % 10
    sum = sum+digit*digit*digit
    temp = temp//10

if sum==num:
    print("this is armstrong number")
else:
    print("this is not armstrong number")    









