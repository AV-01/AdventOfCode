#include <fstream>
#include <iostream>
#include <cstdint>


using namespace std;

int main(){
    ifstream file("input.txt");
    string nums;
    int64_t ans = 0;
    while( getline(file, nums) ){
        int64_t temp = stoi(nums);        
        ans += temp;
    }
    cout << ans << endl;
    return 0;
}