x = 0
z = 0
b = 0
while True:
    y = int(input("Points: "))
    if y > 0:
        z += 1
        if z > b:
            b += 1
        x = x + y
    elif y == -1:
        print(f"Final score: {x}")
        break
    elif y == 0:
        z = 0
        if x > 5:
            x = x - 5
        else:
            x = 0
print(f"Longest streak: {b}")   