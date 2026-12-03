#include <iostream>
#include <fstream>
#include <cstdint>

using namespace std;

int main(){
    int ans = 0;

    ifstream file("input.txt");
    string curr;
    while( getline( file , curr) ){
        int curr_fuel = stoi(curr);
        curr_fuel = curr_fuel / 3 - 2;

        while(curr_fuel > 0){
            ans += curr_fuel;
            curr_fuel = curr_fuel / 3 - 2;
        }
    }

    cout << ans << endl;

    return 0;
}