'''
Reverse a string using loop
'''

string = str(input("Enter a string: "))
reversed_string = ""

for char in string:
    # print(f"Current character: {char}")
    reversed_string = char + reversed_string

print(f"Reversed string: {reversed_string}")