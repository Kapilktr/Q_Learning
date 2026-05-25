'''
Recursive Function:
Create a recursive function to calculate the factorial of a number.
'''

# With Recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n -1)
    


# Without Recursion
# def factorial(n):
#     fact = 1
#     if n == 0 or n == 1:
#         return 1
#     else:
#         for i in range(2, n + 1):
#             fact *= i
#     return fact


print(factorial(5))  