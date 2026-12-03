#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using namespace std;

int main(){
    ifstream file("input.txt");
    string curr;
    getline(file, curr); // Read the polymer string

    bool reacted = true;
    while (reacted) {
        reacted = false;
        string temp = "";
        for (size_t i = 0; i < curr.size(); i++) {
            // Check if there is a next char and if they react
            if (i + 1 < curr.size() && 
                tolower(curr[i]) == tolower(curr[i+1]) && 
                curr[i] != curr[i+1]) {
                i++; // Skip the next character (they destroy each other)
                reacted = true; 
            } else {
                temp += curr[i];
            }
        }
        curr = temp;
    }

    cout << curr.size() << endl;
    return 0;
}