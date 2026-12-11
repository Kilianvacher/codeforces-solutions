#include <bits/stdc++.h>
using namespace std;
 
int main() {
int x, n =0;
string y;
cin >> x;
for(int i = 0; i<x; i++){
    cin>> y;
    if(y == "X++" || y == "++X"){
        n++;
    } else if(y == "X--" || y == "--X"){
        n--;
    }
    
}
cout << n << "\n";
}