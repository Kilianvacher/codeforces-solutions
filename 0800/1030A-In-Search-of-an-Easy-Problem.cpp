
#include <bits/stdc++.h>
using namespace std;
 
int main() {
int n, y = 0;
cin >> n;
 
for(int i =0; i<n; i++){
    int k;
    cin>>k;
    if(k == 1){
        y++;
        break;
    }
}
if(y == 0){
    cout<< "EASY";
} else{
    cout<< "HARD";
}
}