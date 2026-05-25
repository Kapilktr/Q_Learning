print('We are in main File............')

from calculations import addition
from calculations.addition import get_addition
from calculations.addition import *

from calculations.power import cube

result = addition.get_addition(5, 10)
print(f'The result of addition is: {result}')

result2 = get_addition(20, 30)
print(f'The result of addition is: {result2}')

result3 = cube.get_cube(6)
print(f'The result of cube is: {result3}')

print('Players are :', players)
