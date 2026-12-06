import re

PRESSES = 3


def press(value, button):
    # convert to octal
    if button == "oct":
        return int(oct(value)[2:])

    # backspace the last digit (del)
    if button == "bksp":
        return value // 10

    # multiply
    if button[0] == "*":
        return value * int(button[1:])

    # divide

    if button[0] == "/":
        return value // int(button[1:])

    # replace digits
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))

    # append a digit
    return int(str(value) + button)


def explore(value, buttons, presses_left, seen):
    seen.add(value)
    if presses_left == 0:
        return

    for button in buttons:
        explore(press(value, button), buttons, presses_left - 1, seen)


def solve():
    with open("input.txt", "r") as f:
        buttons = re.findall(r"\[(.*?)\]", f.read())

    seen = set()
    explore(0, buttons, PRESSES, seen)
    return sum(seen)

# Test comment
print(solve())
