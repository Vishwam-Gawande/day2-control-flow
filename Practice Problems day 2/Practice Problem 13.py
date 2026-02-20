# WAP to find the greatest of 4 numbers entered by the user


a = int(input("enter fist numbers: "))
b = int(input("enter second numbers: "))
c = int(input("enter third numbers: "))
d = int(input("enter fourth numbers: "))

if (a >= b and a >= c):
    print("first number is largest", a)
elif(b >= c and b >= d):
    print("second number is largest", b)
elif(c >= d):
    print("third number is largest", c)
else:
    print("fourth is largest", d)