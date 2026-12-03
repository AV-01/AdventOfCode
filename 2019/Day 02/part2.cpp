#include <vector>
#include <string>
#include <iostream>
#include <fstream>
#include <cstdint>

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
    string data;
    getline( file, data );

    vector<string> raw_data = split(data, ",");

    bool found = false;

    for(int64_t noun = 0; noun < 100; noun++){
        if(found){
            break;
        }
        for(int64_t verb = 0; verb < 100; verb++){
            if(found){
                break;
            }
            vector<int64_t> program;
            for(string i: raw_data){
                program.push_back(stoi(i));
            }
            
            program[1] = noun;
            program[2] = verb;

            int64_t index = 0;
            while(program[index] != 99){
                int64_t curr_op = program[index];

                int64_t pos1 = program[index + 1];
                int64_t n1 = program[pos1];

                int64_t pos2 = program[index + 2];
                int64_t n2 = program[pos2];

                int64_t target = program[index + 3];

                if(curr_op == 1){
                    program[target] = n1 + n2;
                }
                else{
                    program[target] = n1 * n2;
                }

                index += 4;
            }

            // for(int64_t i : program){
            //     cout << i << ", ";
            // }

            // cout << program[0] << endl;
            if(program[0] == 19690720){
                // cout << "Noun: " << noun << endl;
                // cout << "Verb: " << verb << endl;
                cout << 100*noun + verb << endl;
                found = true;
                break;
            }
        }
    }
    return 0;
}