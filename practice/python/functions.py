def print_twice(string):
    print(string)
    print(string)

# print_twice("Hello World!")

def print_right(string):
    spaces = 40 - len(string)
    print_text = " " * spaces + string
    print(print_text)

# print_right("Monty")
# print_right("Python's")
# print_right("Flying Circus")

def triangle(letter, count):
    for i in range(1, count + 1):
        print(letter * i)

# triangle('L', 5)

def rectangle(letter, width, height):
    for i in range(1, height + 1):
        print(letter * width)

# rectangle('H', 5, 4)


def bottle_verse(count):
    """
    99 bottles of beer on the wall
    99 bottles of beer 
    Take one down, pass it around
    """
    for i in range(count, 0, -1):
        print(f"{i} bottles of beer on the wall")
        print(f"{i} bottles of beer")
        print("Take one down, pass it around")
        print()

bottle_verse(10)

