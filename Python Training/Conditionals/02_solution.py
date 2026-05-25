'''
Movie Ticket Pricing:
Movie tickets are priced based on the age: $12 for adults (18 and over), $8 for children. Everyone else gets a $2 discount on Wednesdays.
'''

age = int(input("Enter your age: "))
day = input("Enter the day of the week: ").strip().lower()
price = 0

price = 12 if age >=18 else 8

if day == "wednesday":
    price -= 2

print(f"Your ticket price is: ${price}")