#include <bits/stdc++.h>
using namespace std;
 
int main() {
int n, tem;
string s;
 
cin >> n;
cin >> s;
for(int i = 0; i<n; i++){
    if(i != n-1){
        if(s[i] == s[i+1]){
        tem++;
    }
    }
 
}
cout << tem;
}