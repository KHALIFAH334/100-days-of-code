heights = []
heights = input("Enter the heights of students separated by spaces: ").split()
total_height = 0
for height in heights:
    total_height += int(height)
len_height = 0
for height in heights:
    len_height += 1
average_height = total_height / len_height if len_height > 0 else 0
print(f"The average height is: {average_height}")