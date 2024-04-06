while True:
    try:
        height = int(input("Height: "))
        break
    except ValueError:
        print("Not a Number")

for i in range(height):
    print("#")
