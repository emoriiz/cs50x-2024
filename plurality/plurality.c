#include <cs50.h>
#include <stdio.h>
#include <string.h>

// Max number of candidates
#define MAX 9

// Candidates have name and vote count
typedef struct
{
    string name;
    int votes;
} candidate;

// Array of candidates
candidate candidates[MAX];

// Number of candidates
int candidate_count;

// Function prototypes
bool vote(string name);
void print_winner(void);

int main(int argc, string argv[])
{
    // Check for invalid usage
    if (argc < 2)
    {
        printf("Usage: plurality [candidate ...]\n");
        return 1;
    }

    // Populate array of candidates
    candidate_count = argc - 1;
    if (candidate_count > MAX)
    {
        printf("Maximum number of candidates is %i\n", MAX);
        return 2;
    }
    for (int i = 0; i < candidate_count; i++)
    {
        candidates[i].name = argv[i + 1];
        candidates[i].votes = 0;
    }

    int voter_count = get_int("Number of voters: ");

    // Loop over all voters
    for (int i = 0; i < voter_count; i++)
    {
        string name = get_string("Vote: ");

        // Check for invalid vote
        if (!vote(name))
        {
            printf("Invalid vote.\n");
        }
    }

    // Display winner of election
    print_winner();
}

// Update vote totals given a new vote
bool vote(string name)
{
   bool found = false;
    for (int i = 0; i < candidate_count; i++)
    {
        if (strcmp(candidates[i].name, name) == 0)
        {
            found = true;
            candidates[i].votes++;
        }
    }

    if (found == true)
    {
        return true;
    } else return false;
}

// Print the winner (or winners) of the election
void print_winner(void)
{
    // Sortiere Kandidaten nach Anzahl der Stimmen in absteigender Reihenfolge
    for (int i = 0; i < candidate_count - 1; i++)
    {
        for (int j = 0; j < candidate_count - i - 1; j++)
        {
            if (candidates[j].votes < candidates[j+1].votes)
            {
                // Tausche die Stimmenanzahl der Kandidaten
                int temp_votes = candidates[j].votes;
                candidates[j].votes = candidates[j+1].votes;
                candidates[j+1].votes = temp_votes;

                // Tausche auch die Indizes der Kandidaten
                char temp_name[100]; // Annahme: Der Name ist ein String mit maximal 100 Zeichen
                strcpy(temp_name, candidates[j].name);
                strcpy(candidates[j].name, candidates[j+1].name);
                strcpy(candidates[j+1].name, temp_name);
            }
        }
    }

    // Gib den Namen des Gewinnerkandidaten aus
    printf("Gewinner: %s\n", candidates[0].name);
}
