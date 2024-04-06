height = input("Height: ")

try:
    height = int(height)
except ValueError:
    print("Not a Number")

for i in range(height):
    print("#")
