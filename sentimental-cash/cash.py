while True:
    try:
        change = int(input("Change: "))
        if change > 0:
            change *= 100
            break
    except ValueError:
        print("Not a Number")

coins = 0

while change >= 25:
    change -= 25
    coins += 1

while change >= 10:
    change -= 10
    coins += 1

while change >= 5:
    change -= 5
    coins += 1

while change >= 1:
    change -= 1
    coins += 1

print(coins)
