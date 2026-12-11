#include <bits/stdc++.h>
using namespace std;
 
int main() {
long long k, n, w, q = 0, p; 
 
cin >> k >>n >> w;
 
    for(int i = 1; i<=w; i++){
        q = q + k * i;
    }
    if(q > n){
        p = q-n;
        cout << p;
    } else{
        cout << 0;
    }
 
}