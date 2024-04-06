from cs50 import get_float

change = get_float("Change: ")
coins = 0

while change >= 0.25:
    change -= 0.25
    coins += 1

while change >= 0.10:
    change -= 0.10
    coins += 1

while change >= 0.05:
    change -= 0.05
    coins += 1

while change >= 0.01:
    change -= 0.01
    coins += 1

print(coins)
