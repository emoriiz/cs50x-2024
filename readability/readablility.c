#include <ctype.h>
#include <cs50.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

int count_letters(string text);
int count_words(string text);

int main(void)
{
    string text = get_string("Text: ");

    int letters = count_letters(text);
    int words = count_words(text);

    printf("letters: %d\n", letters);

    // Compute the Coleman-Liau index

    // Print the grade level
}

int count_letters(string text)
{
    int letters = 0;
    for (int i = 0; text[i] != '\0'; i++)
    {
        printf("hallo\n");
        if((text[i] <= 'A' && text[i] >= 'Z') || (text[i] <= 'a' && text[i] >= 'z'))
        {
            printf("test\n");
            letters++;
        }
    }
    return letters;
}

int count_words(string text)
{
    // Return the number of words in text
    return 1;
}
