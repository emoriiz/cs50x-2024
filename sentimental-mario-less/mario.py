height = input("Height: ")

try:
    height = int(height)
except TypeError:
    print("Not a Number")

for i in range(height):
    print("#")
