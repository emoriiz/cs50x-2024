#include <cs50.h>
#include <stdio.h>

int main(int argc, string argv[])
{
    if(argc == 2)
    {
        int input = atoi(argv[1]);
        if (input >=1 && input <= 99)
        {
            printf("ja\n");
        } else
        {
            printf("Usage: %s key\n", argv[0]);
            return 1;
        }
    }
}
