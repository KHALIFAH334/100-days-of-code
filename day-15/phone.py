def phone(num :str):
    a = ""
    n = 0
    num = num.replace(" ", "")
    num = num.replace("-", "")
    num = num.replace("(", "")
    num = num.replace(")", "")
    num = num.replace("+", "")
    if num.startswith("0") or num.startswith("234"):
        num = num.removeprefix("0")
        num = num.removeprefix("234")
    if num.isnumeric() and len(num) == 10:
        a = "+234" + num
    else:
        return None
    return a

assert phone("0801 234 5678") == "+2348012345678"
assert phone("234(801)2345678") == "+2348012345678"
assert phone("+234 801-234-5678") == "+2348012345678"
assert phone("08031234567") == "+2348031234567"
assert phone("8012345678") == "+2348012345678"
assert phone("234801234567²") == "+2348012345678"
assert phone("803123456") == None
assert phone("abc") == None
assert phone("") == None

if __name__ == "__main__":
    print(phone("²"))