vowels="aeiouAEIOU"
word=input('enter a word:')
flag=0
for char in word:
    if char in vowels:
        flag=1
        break
if(flag==1):
 print("Given string contains vowel")
else:
 print("Given string not contains vowel")
