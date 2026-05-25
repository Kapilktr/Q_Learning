'''
Functions with *args:
Create a function that takes variable number of arguments and returns their sum. 
'''

def sum_of_args(*args):
    sum = 0
    for i in args:
        sum += i
    return sum

result = sum_of_args(1, 2, 3, 4, 5)
print(f"Sum : {result}")
