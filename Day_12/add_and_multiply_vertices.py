x = input("Which Operation do you want to perform? (+/*):")

def get_input():
    x = []
    y = []
    x = input("Enter X0 to Xn separated by commas: ").split(',')
    y = input("Enter X0 to Xn separated by commas: ").split(',')
    return [int(i) for i in x], [int(i) for i in y]

def add_vertices():
    x, y = get_input()
    result = [i + j for i, j in zip(x, y)]
    print("The sum of the vertices is: ", result)

def multiply_vertices():
    x, y = get_input()
    result = [i * j for i, j in zip(x, y)]
    print("The product of the vertices is: ", result)
if x == '+':
    add_vertices()
elif x == '*':
    multiply_vertices()
else:
    raise ValueError("Invalid operation. Please choose '+' for addition or '*' for multiplication.")