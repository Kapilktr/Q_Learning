'''
Function returning multiple values:
Create a function that returns both the area and circumference of a circle given its radius.
'''


import math

def circle_properties(radius):
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    return area, circumference

a, c = circle_properties(5)
print(f"Area : {a:.2f}, Circumference: {c:.2f}")  