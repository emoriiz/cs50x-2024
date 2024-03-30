#include <cs50.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, string argv[])
{
    if(argc == 2)
    {
        int input = atoi(argv[1]);
        printf("%d\n", input);

        if (input >=1 && input <= 256)
        {
            string word = get_string("plaintext: ");

            for (int i = 0; word[i] != '\0'; i++)
            {
                
            }
        } else
        {
            printf("Usage: %s key\n", argv[0]);
            return 1;
        }
    }
}
