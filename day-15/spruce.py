def spruce(x):
    print("a spruce!")
    spruce(x -1)
    spruce = "a"
    height = x
    counter = 1
    height_counter = 1
    space_row = height - height_counter
    space = " "
    n = 0

    while height_counter <= height:
        d = space * space_row
        n += counter + len(d)
        print(d + spruce * counter)
        counter += 2
        height_counter += 1
        space_row -= 1
    print(space * (height - 1) + spruce)
    n += len(space * (height - 1) + spruce)
    print(n)

if __name__ == "__main__":
    x = int(input("How tall is the tree? "))
    spruce(x)