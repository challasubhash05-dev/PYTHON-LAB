import random;
a=random.randrange(1,10);
b=int(input("Enter number"))
while a!=b:
    print("incorrect")
    b=int(input("guess number between 1 and 10:"))
else:
    print("correct")
