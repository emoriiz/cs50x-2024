#include <cs50.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, string argv[])
{
    if(argc == 2)
    {
        int input = atoi(argv[1]);

        if (input >=1 && input <= 256)
        {
            input %= 26;
            printf("Input: %d\n", input);
            string word = get_string("plaintext:  ");

            for (int i = 0; word[i] != '\0'; i++)
            {
                if ((word[i] >= 'A' && word[i] <= 'Z') || (word[i] >= 'a' && word[i] <= 'z'))
                {
                word[i] += input;
                }
            }
            printf("ciphertext: %s\n", word);
            return 0;
        } else
        {
            printf("Usage: %s key\n", argv[0]);
            return 1;
        }
    }
}
