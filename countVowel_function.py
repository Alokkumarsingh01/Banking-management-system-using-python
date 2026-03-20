def count_voewl(s):
    vowel = "aeiouAEIOU"
    count = 0
    for char in s :
        if char in vowel:
            count+=1
    return count

text = input("Enter the string:-")
print("count the vowel",count_voewl(text))









