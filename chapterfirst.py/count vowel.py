s=input("enter the word :")
count=0
for char in s.lower():
    if char in "aeiou":
        print("vowel")
        count=count+1
print("total number of vowels in the word is:",count)