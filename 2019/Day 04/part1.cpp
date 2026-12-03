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
    while(num > 0){
        int new_dig = num % 10;
        if(last_dig == new_dig){
            return true;
        }
        last_dig = new_dig;
        num /=  10;
    }
    return false;
}