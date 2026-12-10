def swap_case(s):
    n = 0
    a = ""
    for words in s:
        if words.isupper():
            word = words.lower()
        else:
            word = words.upper()  
        a += word
        n += 1
    print(n)
    return a
y = input()
print(swap_case(y))
print(len(y))
