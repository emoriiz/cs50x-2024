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

    while (change >= 25)
    {
        change -= 25;
        coins++;
    }

    printf("coins: %d\n", coins);
    printf("change: %d\n", change);

    while (change >= 10)
    {
        change -= 10;
        coins++;
    }

    printf("coins: %d\n", coins);
    printf("change: %d\n", change);

    while (change >= 5)
    {
        change -= 5;
        coins++;
    }

    printf("coins: %d\n", coins);
    printf("change: %d\n", change);

    while (change >= 1)
    {
        change -= 1;
        coins++;
    }

    printf("coins: %d\n", coins);
    printf("change: %d\n", change);


    printf("%d\n", coins);
}
