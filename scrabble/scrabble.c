#include <cs50.h>
#include <ctype.h>
#include <stdio.h>

int main(void)
{
    int score1 = 0;
    int score2 = 0;

    string player1 = get_string("Player1: ");
    string player2 = get_string("Player2: ");

    for (int i = 0; player1[i] != '\0'; i++)
    {
        printf("%c", toupper(player1[i]));
    }
    printf("\n");

    //printf("Score1: %d\n", score1);
    //printf("Player1: %s\n", player1);
}
