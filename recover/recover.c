#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[])
{
    // Accept a single command-line argument
    if (argc != 2)
    {
        printf("Usage: ./recover FILE\n");
        return 1;
    }

    // Open the memory card
    FILE *card = fopen(argv[1], "r");

    // File for the output image
    FILE *recovered = NULL;

    int counter = 0;

    char *filename = malloc(8 * sizeof(char));

    /* Create a buffer for a block of data -> the camera writes the data in blocks of 512 byte
     * on the memory card */
    uint8_t buffer[512];

    // While there's still data left to read from the memory card
    while (fread(buffer, 1, 512, card) == 512)
    {
        // check if the jpag pettern is there
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff)
        {
            if (counter == 0)
            {
                sprintf(filename, "%03d.jpg", counter);
                recovered = fopen(filename, "w");
                fwrite(buffer, 1, 512, recovered);
                counter++;
            }
            // if the next image starts, close the file from the previous image and open a new one
            else if (counter > 0)
            {
                fclose(recovered);
                sprintf(filename, "%03d.jpg", counter);
                recovered = fopen(filename, "w");
                fwrite(buffer, 1, 512, recovered);
                counter++;
            }
        }
        // if the image is not completed, write the next block of date in the file
        else if (counter > 0)
        {
            fwrite(buffer, 1, 512, recovered);
        }
    }
    free(filename);
    fclose(card);
    fclose(recovered);
}
