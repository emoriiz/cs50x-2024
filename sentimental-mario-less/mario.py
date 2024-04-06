while True:
    try:
        height = int(input("Height: "))
        break
    except ValueError:
        print("Not a Number")

space = height - 1

for i in range(height):
    print(f" " * space + "#" * i)
    space -= 1
