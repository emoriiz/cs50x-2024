while True:
    try:
        height = int(input("Height: "))
        break
    except ValueError:
        print("Not a Number")

space = height - 1
i = 1

while i <= height:
    print(f" " * space + "#" * i)
    space -= 1
    i += 1
