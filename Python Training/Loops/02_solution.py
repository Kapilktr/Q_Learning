'''
Sum of Even Numbers:
Calculate the sum of even numbers up to a given number n.
'''

number = int(input("Enter a number: "))
sum = 0
for i in range(1, number + 1):
    if i % 2 == 0:
        sum += i
print("The sum of even numbers up to", number, "is:", sum)