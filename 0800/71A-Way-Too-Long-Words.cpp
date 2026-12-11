#include <bits/stdc++.h>
using namespace std;
 
int main() {
    int a;
    string b;
    cin >> a;
    for(int i = 0; i<a; i++){
        cin >> b;
        int tamanho = b.length();
        if(tamanho>10){
            cout << b[0] << tamanho-2 << b[tamanho-1]<<"\n";
        }else{
            cout << b<<"\n";
        }
    }
}