#include <cs50.h>
#include <ctype.h>
#include <stdio.h>

string upper_string(string word);
int check_score(string word);

int main(void)
{
    string player1 = upper_string(get_string("Player1: "));
    string player2 = upper_string(get_string("Player2: "));

    if (check_score(player1) > check_score(player2))
    {
        printf("Player 1 wins!");
    }
    else if (check_score(player1) < check_score(player2))
    {
        printf("Player 2 wins!");
    }
    else
    {
        printf("Tie!");
    }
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
    int score = 0;
    for (int i = 0; word[i] != '\0'; i++)
    {
        if (word[i] == 'A' || word[i] == 'E' || word[i] == 'I' || word[i] == 'L' ||
            word[i] == 'N' || word[i] == 'O' || (word[i] >= 'R' && word[i] <= 'U'))
        {
            score += 1;
        }
        else if (word[i] == 'D' || word[i] == 'G')
        {
            score += 2;
        }
        else if (word[i] == 'B' || word[i] == 'C' || word[i] == 'M' || word[i] == 'P')
        {
            score += 3;
        }
        else if (word[i] == 'F' || word[i] == 'H' || word[i] == 'V' || word[i] == 'W' ||
                 word[i] == 'Y')
        {
            score += 4;
        }
        else if (word[i] == 'K')
        {
            score += 5;
        }
        else if (word[i] == 'J' || word[i] == 'X')
        {
            score += 8;
        }
        else if (word[i] == 'Q' || word[i] == 'Z')
        {
            score += 10;
        }
    }
    return score;
}
