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


    // first pass
    map<pair<int, int>, int> wire_path1;

    string wire1;
    getline(file, wire1);
    vector<string> path1 = split(wire1, ",");

    int x = 0;
    int y = 0;
    int signal_time = 1;
    for(string p : path1){
        char curr_dir = p[0];
        int t = stoi(p.substr(1));
        pair<int, int> d = dirs[curr_dir];
        int dx = d.first;
        int dy = d.second;

        while(t > 0){
            x += dx;
            y += dy;
            if(wire_path1[{x,y}] == 0){
                wire_path1[{x,y}] = signal_time;
            }
            // else{
            //     signal_time = wire_path1[{x,y}];
            // }
            t--;
            signal_time++;
        }
    }
    

    // second pass
    map<pair<int, int>, int> wire_path2;

    string wire2;
    getline(file, wire2);
    vector<string> path2 = split(wire2, ",");

    x = 0;
    y = 0;
    signal_time = 1;
    for(string p : path2){
        char curr_dir = p[0];
        int t = stoi(p.substr(1));
        pair<int, int> d = dirs[curr_dir];
        int dx = d.first;
        int dy = d.second;

        while(t > 0){
            x += dx;
            y += dy;
            if(wire_path2[{x,y}] == 0){
                wire_path2[{x,y}] = signal_time;
            }
            // else{
            //     signal_time = wire_path2[{x,y}];
            // }
            t--;
            signal_time++;
        }
    }
    

    int min_dist = numeric_limits<int>::max();

    for(const auto& [key, value] : wire_path1){
        // if(value == 2){
        //     min_dist = min(min_dist, abs(key.first) + abs(key.second));
        //     // cout << "(" << key.first << ", " << key.second << "): " << value;
        //     // cout << endl;
        // }

        if(wire_path2[key] != 0){
            min_dist = min(min_dist, abs(value) + abs(wire_path2[key]));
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
