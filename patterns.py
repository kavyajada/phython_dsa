# n=5
# for i in range(n):
#     for j in range(n):
#         print("*",end="")

# n=5
# for i in range(n):
#     for j in range(n):
#         print("*",end="")
#     print()

# n=4
# for i in range(1,n+1):
#     print("*" * i)

# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end="")
#     for j in range(2*i+1):
#         print("*",end="")
#     print()

# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end="")
#     for j in range(2*i+1):
#         print("*",end="")
#     print()
# for i in range(n-2,-1,-1):
#     for j in range(n-i-1):
#       print(" ",end="")
#     for j in range(2*i+1):
#       print("*",end="")
#     print()


n = 5

for i in range(n):
    if i == 0 or i==n-1:
        print("* " * n)
    else:
        print("* " + "  " * (n-2) + "*")


