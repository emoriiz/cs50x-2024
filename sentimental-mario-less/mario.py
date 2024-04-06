height = input("Height: ")

while True:
    try:
        height = int(height)
        break
    except ValueError:
        print("Not a Number")

for i in range(height):
    print("#")
