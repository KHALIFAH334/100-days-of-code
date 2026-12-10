x = 100
z = 0
while True:
    print(f"Current balance: {x}")
    y = int(input("Transaction: "))
    if y == 0:
        print(f"Final balance: {x}")
        break
    elif x + y < 0:
        print("Insufficient funds!")
    else:
        x = x + y
        z += 1
print(f"Successful transactions: {z}")