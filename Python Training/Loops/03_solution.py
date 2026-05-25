'''
Multiplication Table:
Print the multiplication table for a given number upto 10, but skip the fifth iteration.
'''

number = int(input("Enter a number: "))

for i in range(1, number + 1):
    if i == 5:
        continue
    print(f"{number} x {i} = {number * i}")

