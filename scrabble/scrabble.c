#include <cs50.h>
#include <ctype.h>
#include <stdio.h>

string upper_string(string word);

int main(void)
{
    int score1 = 0;
    int score2 = 0;

    string player1 = upper_string(get_string("Player1: "));
    string player2 = upper_string(get_string("Player2: "));




    //printf("Score1: %d\n", score1);
    printf("Player1: %s\n", player1);
}



string upper_string(string word)
{
    for (int i = 0; word[i] != '\0'; i++)
    {
        word[i] = toupper(word[i]);
    }
    return word;
}

int check_score(string word)
{
    for (int i = 0; word[i] != '\0'; i++)
    {
        if(word[i] == )
        {
            score1 += 1;
        } else if ()
    }
}
