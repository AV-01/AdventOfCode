#include <cstdint>
#include <iostream>
#include <format>

using namespace std;


int main(){
    __uint128_t x = (__uint128_t(1) << 3) - 1;
    cout << format("{}\n", x) << endl;

    return 0;
}