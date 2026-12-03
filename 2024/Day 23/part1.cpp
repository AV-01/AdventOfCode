#include <iostream>
#include <fstream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <set>
#include <vector>
#include <algorithm>
using namespace std;

int main(){
    ifstream file("input.txt");
    string myText;

    unordered_map<string, unordered_set<string>> connections;

    while( getline(file, myText) ){ 
        string node1, node2;
        node1 = myText.substr(0, 2);
        node2 = myText.substr(3, 5);

        connections[node1].insert(node2);
        connections[node2].insert(node1);
    }

    set<vector<string>> triangles;

    for(const auto& [key, value] : connections){
        vector<string> value2;
        for(string val: value){
            value2.push_back(val);
        }
        for(size_t n1 = 0; n1 < value2.size(); n1++){
            for(size_t n2 = n1+1; n2 < value2.size(); n2++){
                string node1 = value2[n1];
                string node2 = value2[n2];

                if(connections[node2].count(node1) == 1){
                    vector<string> triangle{key, node1, node2};
                    sort(triangle.begin(), triangle.end());
                    triangles.insert(triangle);
                }
            }
        }
    }

    int t = 0;

    for(vector<string> triangle : triangles){
        for(string node : triangle){
            if(node.substr(0,1) == "t"){
                t++;
                break;
            }
        }
    }
    cout << t << '\n';

    return 0;
}