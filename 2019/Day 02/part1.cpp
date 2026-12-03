#include <vector>
#include <string>
#include <iostream>
#include <fstream>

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
    vector<long long> program;
    for(string i: raw_data){
        program.push_back(stoi(i));
    }
    
    program[1] = 12;
    program[2] = 2;

    long long index = 0;
    while(program[index] != 99){
        long long curr_op = program[index];

        long long pos1 = program[index + 1];
        long long n1 = program[pos1];

        long long pos2 = program[index + 2];
        long long n2 = program[pos2];

        long long target = program[index + 3];

        if(curr_op == 1){
            program[target] = n1 + n2;
        }
        else{
            program[target] = n1 * n2;
        }

        index += 4;
    }

    // for(long long i : program){
    //     cout << i << ", ";
    // }

    cout << program[0] << endl;

    return 0;
}