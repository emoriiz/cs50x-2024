import csv
import sys


def main():

    # list
    database = []
    # dictionary
    str = {}

    # Check for command-line usage
    if len(sys.argv) != 3:
        print("need two command-line arguments")
    else:
        # Read database file into a variable
        with open(sys.argv[1], "r") as file:
            reader = csv.reader(file)
            for row in reader:
                database.append(row)

            for value in database:
                print(value)


        # Read DNA sequence file into a variable
        with open(sys.argv[2], "r") as file:
            sequence = file.read()

            for value in sequence:
                print(value, end="")



        # Find longest match of each STR in DNA sequence
        for i in range(1, len(database[0])):
            subsequence = "".join(x for x in database[0][i])

            results[subsequence] = longest_match(sequence, subsequence)

        sequenceDNA = list(str.values())

        # Check database for matching profiles
        for person in database[1:][0:]:
            personDNA = [int(i) for i in person[1:]]

            if personDNA == sequenceDNA
                sys.exit(person[0])

def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in seqeuence, return longest run found
    return longest_run


main()
