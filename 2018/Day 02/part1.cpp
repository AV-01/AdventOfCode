#include <fstream>
#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>

using namespace std;

int main(){
    ifstream file("input.txt");
    string curr;

    int two_counts = 0;
    int three_counts = 0;

    while( getline(file, curr) ){
        vector<string> letters;
        unordered_map<char, int> counter;
        for(char letter: curr){
            counter[letter]++;
        }

        // check for 2 counts
        for(auto i = counter.begin(); i != counter.end(); i++){
            if(i -> second == 2){
                two_counts++;
                break;
            }
        }

        // check for 3 counts
        for(auto i = counter.begin(); i != counter.end(); i++){
            if(i -> second == 3){
                three_counts++;
                break;
            }
        }
    }
    cout << two_counts * three_counts << endl;
    return 0;
}