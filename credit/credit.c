#include <cs50.h>
#include <stdio.h>

int main(void)
{
    long number = get_long("Number: ");

    while (number >= 10)
    {
        number /= 10;
    }

    if(number == 5)
    {
        printf("MASTERCARD\n");
    } else if(number == 4)
    {
        printf("VISA\n");
    } else if(number == 3)
    {
        printf("AMAX\n");
    } else
    {
        printf("INVALID\n");
    }
}
