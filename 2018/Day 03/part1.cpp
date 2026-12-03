#include <string>
#include <fstream>
#include <iostream>
#include <map>
#include <unordered_map>
#include <set>
#include <unordered_set>
#include <vector>

using namespace std;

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

int main(){
    ifstream file("input.txt");
    string curr;

    map<pair<int, int>, int> visited;

    while( getline(file, curr) ){
        vector<string> results = split(curr, " ");
        vector<string> coords = split(results[2],",");
        vector<string> wl = split(results[3],"x");

        int x = stoi(coords[0]);
        int y = stoi(coords[1].substr(0, coords[1].size() - 1));

        int w = stoi(wl[0]);
        int l = stoi(wl[1]);

        // cout << x << ' ' << y << ": " << w << ' ' << l << endl;

        for(int i = x; i < x + w; i++){
            for(int j = y; j < y + l; j++){
                // set<int> temp_coords{i, j};
                visited[pair{i, j}]++;
                // cout << i << ' ' << j << endl;
            }
        }
    }

    int ans = 0;
    for(const auto& [key, value] : visited){
        if(value >= 2){
            ans++;
        }
        // for(int i : key){
        //     cout << i << ' ';
        // }
        // cout << ": " << value << endl;
    }

    cout << ans << endl;
    return 0;
}