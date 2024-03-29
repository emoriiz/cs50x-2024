#include <cs50.h>
#include <stdio.h>

int main(void)
{
    int change;
    int coins = 0;

    do
    {
        change = get_int("Change owed: ");
    }
    while (change < 0);

    coins += change / 25;
    change -= (change % 25);

    printf("coins: %d\n", coins);
    printf("change: %d\n", change);

    coins += change / 10;
    change -= (change % 10);

    printf("coins: %d\n", coins);
    printf("change: %d\n", change);

    coins += change / 5;
    change -= (change % 5);

    printf("coins: %d\n", coins);
    printf("change: %d\n", change);

    coins += change / 1;
    change -= (change % 1);

    printf("coins: %d\n", coins);
    printf("change: %d\n", change);

    printf("%d\n", coins);
}
