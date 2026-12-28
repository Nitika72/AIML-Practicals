# Experiment 13: Write a Python program to represent the classic AI Blocks World Problem and check the validity of stacking states (on, clear, on_table).

blocks = ['A', 'B', 'C']

on = [('A', 'B'), ('B', 'C')]
on_table = ['C']

def is_clear(block):
    for x, y in on:
        if y == block:
            return False
    return True

def check_state():
    print("Blocks World State:")

    for x, y in on:
        print(x, "is on", y)

    for block in on_table:
        print(block, "is on the table")

    print("\nClear Blocks:")
    for block in blocks:
        if is_clear(block):
            print(block)

    valid = True

    for x, y in on:
        if x == y:
            valid = False

    if valid:
        print("\nStacking State is Valid")
    else:
        print("\nStacking State is Invalid")

check_state()