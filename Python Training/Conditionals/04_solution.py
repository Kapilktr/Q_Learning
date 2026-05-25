'''
Fruit Ripeness Checker:
Determine if a fruit is ripe, overripe, or unripe based on its color.(e.g., Banana: yellow = ripe, brown = overripe, green = unripe)
'''


fruit = "Banana"
color = str(input("Enter the color of the fruit (yellow, brown, green): ")).lower()

if fruit == "Banana":
    if color == "yellow":
        print("ripe")
    elif color == "brown":
        print("overripe")
    elif color == "green":
        print("unripe")
    else:
        print("Color not recognized")

else:
    print("Don't have information about this fruit")