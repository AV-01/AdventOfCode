#include <map>
#include <fstream>
#include <vector>
#include <string>
#include <iostream>
#include <cmath>
#include <limits>

using namespace std;

vector<string> split(string s, const string& delimiter);

map<char, pair<int, int>> dirs = {
    {'U',{0,1}}, 
    {'D',{0, -1}},
    {'L',{-1, 0}},
    {'R',{1, 0}},
};

int main(){
    ifstream file("input.txt");

    map<pair<int, int>, int> wire_paths;

    // do the whole thing twice
    for(int i = 0; i < 2; i++){
        string wire;
        getline(file, wire);
        vector<string> path = split(wire, ",");

        int x = 0;
        int y = 0;
        for(string p : path){
            char curr_dir = p[0];
            int t = stoi(p.substr(1));
            pair<int, int> d = dirs[curr_dir];
            int dx = d.first;
            int dy = d.second;

            while(t > 0){
                x += dx;
                y += dy;
                if(i == 0 && wire_paths[{x,y}] == 1){
                }
                else{
                    wire_paths[{x,y}]++;
                }
                t--;
            }
        }
    }

    int min_dist = numeric_limits<int>::max();

    for(const auto& [key, value] : wire_paths){
        if(value == 2){
            min_dist = min(min_dist, abs(key.first) + abs(key.second));
            // cout << "(" << key.first << ", " << key.second << "): " << value;
            // cout << endl;
        }
    }

    cout << min_dist << endl;

    return 0;
}

vector<string> split(string s, const string& delimiter) {
    vector<string> tokens;
    size_t pos = 0;
    string token;
    while ((pos = s.find(delimiter)) != string::npos) {
        token = s.substr(0, pos);
        tokens.push_back(token);
        s.erase(0, pos + delimiter.length());
    }
    tokens.push_back(s);

    return tokens;
}
