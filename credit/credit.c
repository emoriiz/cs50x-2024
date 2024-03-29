#include <cs50.h>
#include <stdio.h>

int main(void)
{
    long number;

    do
    {
        number = get_long("Number: ");
    }
    while (number <= 0);

    int sum = 0;
    int count = 0;
    bool isSecond = false;
    int firstTwoDigits = 0;

    while (number > 0)
    {
        int digit = number % 10;
        number /= 10;
        count++;

        if (number == 0)
        {
            firstTwoDigits = digit;
        }
        else if (number < 10 && number != 0)
        {
            firstTwoDigits = number * 10 + digit;
        }

        if (isSecond)
        {
            digit *= 2;
            while (digit > 0)
            {
                sum += digit % 10;
                digit /= 10;
            }
        }
        else
        {
            sum += digit;
        }

        isSecond = !isSecond;
    }

    bool isValid = (sum % 10 == 0);

    if (isValid && (count == 13 || count == 15 || count == 16))
    {
        if (firstTwoDigits == 34 || firstTwoDigits == 37)
        {
            printf("AMEX\n");
        }
        else if (firstTwoDigits >= 51 && firstTwoDigits <= 55)
        {
            printf("MASTERCARD\n");
        }
        else if (firstTwoDigits / 10 == 4)
        {
            printf("VISA\n");
        }
        else
        {
            printf("INVALID\n");
        }
    }
    else
    {
        printf("INVALID\n");
    }
}







#include <cs50.h>
#include <stdio.h>

int main(void)
{
    long number;

    do
    {
        number = get_long("Number: ");
    }
    while (number <= 0);

    int counter = 0;

    while (number >= 10)
    {
        number /= 10;
        counter++;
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
