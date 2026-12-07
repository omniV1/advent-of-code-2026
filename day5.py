def append(value,button): 

    if value == 0:
        return button
    else:
        return int(str(value) + str(button))

print(append(0, 9))    # 9
print(append(9, 9))    # 99
print(append(12, 3))   # 123

def multiply(value, button):
    
    return value * button

print(multiply(0, 9))    # 9
print(multiply(9, 9))    # 99
print(multiply(12, 3))   # 123

def divide(value,button):
    
    return value // button

print(divide(0, 9))    # 9
print(divide(9, 9))    # 99
print(divide(12, 3))   # 123

def backspace(value):

    return(value // 10)

print(backspace(123))   # 12
print(backspace(26))    # 2
print(backspace(9))     # 0

def octal(value):

    return int(oct(value)[2:])

print(octal(123))   # 173
print(octal(173))   # 255
print(octal(9))     # 11
print(octal(0))     # 0

def replace_digits(value, old, new):
     return int(str(value).replace(str(old), str(new)))

print(replace_digits(101, 1, 8))   # 808
print(replace_digits(0, 0, 8))     # 8
print(replace_digits(9, 1, 9))     # 9

def press(value, button):
    b = button.strip("[]")

    if b[0] == "*":
        return multiply(value, int(b[1:]))
    elif b[0] == "/":
        return divide(value, int(b[1:]))
    elif "->" in b:
        old, new = b.split("->")
        return replace_digits(value, old, new)
    elif b == "oct":
        return octal(value)
    elif b == "bksp":
        return backspace(value)
    else:
        return append(value, int(b))

print(press(0, "[5]"))       # 5
print(press(5, "[*7]"))      # 35
print(press(35, "[/2]"))     # 17
print(press(17, "[1->9]"))   # 97
print(press(9, "[oct]"))     # 11
print(press(26, "[bksp]"))   # 2

with open("day5puzzle.txt") as f:
    buttons = f.read().split()

seen = {0}

current = {0}

while current:

    next_level = set()

    for value in current:

        for button in buttons:

            result = press(value,button)

            if result > 9999:
                result = value

            next_level.add(result)



    current = next_level - seen 
    seen.update(current)
print(sum(seen))
