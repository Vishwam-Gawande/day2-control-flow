# write a progeram the factorial of fist n numbers.(using for)


# n = 5
# fact = 1
# i = 1

# while i <=n:
#     sum *=i
#     i += 1

# print("total sum =", sum)

n = 5
fact = 1 

for i in range(1, n+1):
    fact *= i

print("factorial = ", fact)