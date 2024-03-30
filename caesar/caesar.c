#include <cs50.h>
#include <stdio.h>

int main(int argc, string argv[])
{
    if (argv[1] >=1 && argv[1] <= 99)
    {
        printf("ja\n");
    } else
    {
        printf("Usage: %s key\n", argv[0]);
        return 1;
    }
}
