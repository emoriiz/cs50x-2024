#include <cs50.h>
#include <stdio.h>

int main(void)
{
    int hight;

    do
    {
        hight = get_int("hight: ");
    }
    while (hight < 1);

    int space = hight - 1;
    int brick = 1;

    for (int i = 0; i < hight; i++)
    {
        for (int j = space; j > 0; j--)
        {
            printf(" ");
        }

        for (int k = 0; k < brick; k++)
        {
            printf("#");
        }

        printf("  ");

        for (int k = 0; k < brick; k++)
        {
            printf("#");
        }

        printf("\n");
        space--;
        brick++;
    }
}
