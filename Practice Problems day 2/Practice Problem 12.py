# WAP to find the greatest of 3 numbers entered by the user


a = int(input("enter fist numbers: "))
b = int(input("enter second numbers: "))
c = int(input("enter third numbers: "))

if (a >= b and a >= c):
    print("first number is largest", a)
elif(b >= c):
    print("second number is largest", b)
else:
    print("third is largest", c)


