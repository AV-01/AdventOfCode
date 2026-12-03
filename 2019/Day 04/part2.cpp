#include <string>
#include <fstream>
#include <iostream>

using namespace std;

bool isIncreasing(int num);
bool hasDouble(int num);

int main(){
    ifstream file("input.txt");
    string raw;
    getline( file, raw );

    int num1 = stoi(raw.substr(0, 6));
    int num2 = stoi(raw.substr(7));

    int ans = 0;
    for(int i = num1; i < num2; i++){
        if(isIncreasing(i) && hasDouble(i)){
            ans++;
        }
    }

    cout << ans << endl;

    // cout << "112233: " << isIncreasing(112233) << ", " << hasDouble(112233) << endl;
    // cout << "123444: " << isIncreasing(123444) << ", " << hasDouble(123444) << endl;
    // cout << "111122: " << isIncreasing(111122) << ", " << hasDouble(111122) << endl;

    return 0;
}

bool isIncreasing(int num){
    int last_dig = num % 10;
    num /= 10;
    while(num > 0){
        int new_dig = num % 10;
        if(last_dig < new_dig){
            return false;
        }
        last_dig = new_dig;
        num /=  10;
    }
    return true;
}

bool hasDouble(int num){
    int last_dig = num % 10;
    num /= 10;
    int counter = 1;
    while(num > 0){
        int new_dig = num % 10;
        if(last_dig == new_dig){
            // cout << last_dig << " " << new_dig << endl;
            counter++;
        }else if(counter == 2){
            return true;
        }else{
            counter = 1;
        }
        last_dig = new_dig;
        num /=  10;
    }
    return counter == 2;
}