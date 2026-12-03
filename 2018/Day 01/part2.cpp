#include <fstream>
#include <iostream>
#include <cstdint>
#include <vector>
#include <unordered_set>
using namespace std;

int main(){
    ifstream file("input.txt");
    string nums;

    int64_t ans = 0;
    vector<int64_t> all_nums;
    unordered_set<int64_t> visited{};

    while( getline(file, nums) ){
        int64_t temp = stoi(nums);        
        all_nums.push_back(temp);
    }

    int64_t i = 0;
    while(visited.count(ans) == 0){
        visited.insert(ans);
        ans += all_nums[i];
        i++;
        i %= all_nums.size();
    }
    cout << ans << endl;
    return 0;
}