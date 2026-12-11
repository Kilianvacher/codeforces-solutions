#include <bits/stdc++.h>
using namespace std;
 
int main() {
int problemas, Pet, Vas, Ton, qnt = 0,qCerta = 0;
 
cin >> problemas;
 
for(int i = 0; i<problemas; i++){
    cin >> Pet >> Vas >> Ton;
    
    if(Pet == 1){
        qnt++;
    } if(Vas == 1){
        qnt++;
    } if(Ton == 1){
        qnt++;
    }
    if(qnt >= 2){
        qCerta++;
    }
    Pet = 0;
    Vas = 0;
    Ton = 0;
    qnt = 0;
}
cout<< qCerta;
}