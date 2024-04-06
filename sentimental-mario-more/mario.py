while True:
    try:
        height = int(input("Height: "))
        if height > 0 and height != 9:
            break
    except ValueError:
        print("Not a Number")

space = height - 1
i = 1

while i <= height:
    print(f" " * space + "#" * i + "  " + "#" * i)
    space -= 1
    i += 1
