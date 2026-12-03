#include <fstream>
#include <iostream>
#include <vector>
#include <string>
#include <unordered_set>
#include <unordered_map>

using namespace std;

string remove_ind(string temp, int i){
    return temp.substr(0, i) + temp.substr(i+1, temp.size());
}

int main(){
    ifstream file("input.txt");
    string curr;
    unordered_map<int, unordered_set<string>> seen;
    while( getline(file, curr) ){
        for(size_t i = 0; i < curr.size(); i++){
            string temp = remove_ind(curr, i);
            if(seen[i].count(temp) == 1){
                cout << temp << endl;
            }
            else{
                seen[i].insert(temp);
            }
        }
    }
    return 0;
}