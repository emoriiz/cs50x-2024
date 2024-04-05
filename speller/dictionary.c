// Implements a dictionary's functionality

#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>

#include "dictionary.h"

// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
} node;

// TODO: Choose number of buckets in hash table
const unsigned int N = 26;

// Hash table
node *table[N];

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    // TODO
    return false;
}

// Hashes word to a number
unsigned int hash(const char *word)
{
    // TODO: Improve this hash function
    return toupper(word[0]) - 'A';
}

// Loads dictionary into memory, returning true if successful, else false
bool load(const char *dictionary)
{
    // Open the dictionary file
    FILE *source = fopen(dictionary, "r");
    if (source == NULL)
    {
        return false;
    }

    // create linked list
    node *list = NULL;

    // declar word variable
    char scannedWord[LENGTH + 1];
    // Read each word in the file
    while (fscanf(source, "%s", scannedWord) != EOF)
    {
        printf("%s\n", scannedWord);
        node *n = malloc(sizeof(note));
        strcpy(n->word, scannedWord);
        n -> next = list;
        list = n;
        free(n);
    }

        // Add each word to the hash table

    // Close the dictionary file
    fclose(source);


    // hilfen
    // node *n = malloc(sizeof(note));
    // strcpy(n->word, "Hello");
    // n->next = NULL;
    return false;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    // TODO
    return 0;
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    // TODO
    return false;
}
