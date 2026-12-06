#include <stdio.h>

int main() {
    // Declare a character array to store all the alphabets
    char alphabets[27]; // 26 letters + 1 for the null terminator '\0'

    // Fill the array with alphabets
    for (int i = 0; i < 26; i++) {
        alphabets[i] = 'a' + i; // 'a' + 0 = 'a', 'a' + 1 = 'b', ..., 'a' + 25 = 'z'
    }

    // Add the null terminator at the end to make it a valid C string
    alphabets[26] = '\0';

    // Print the alphabets
    printf("Alphabets: %s\n", alphabets);

    return 0;
}