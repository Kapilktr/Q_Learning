file = open('youtube.txt', 'w')  # it will create a file named youtube.txt iff we write 'w' in the open function

try: 
    file.write('This is a test file for writing to a file in Python.\n')
finally:
    file.close() # it will close the file after writing to it


# by using this method, we don't need to explicitly close the file
with open('youtube.txt', 'w') as file:
    file.write('Another way to write a file in python.')
