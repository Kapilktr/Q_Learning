print('We are in Addition File...............')

players = {'Rohit':45,'KL':1,'Virat':18}

def get_addition(x,y):
    add = x  + y
    print(f'Addition of {x} & {y} is {add}')
    return add

def get_multiplication(x,y):
    mul = x * y
    print(f'Multiplication of {x} & {y} is {mul}')
    return mul

print('Value of Name Variable is Addition File is :', __name__)

if __name__ == "__main__":
    get_addition(10,20)
    print('Value of Name Variable is Addition File is :', __name__)