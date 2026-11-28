#include <bits/stdc++.h> //ejercicio de python en cpp 
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int line;
    int t;
    cin>>t;
    for(int i=0;i<t;i++){
        cin>>line;
        if (line&(line-1)){
            cout<<"YES"<<endl;
        }
        else{
            cout<<"NO"<<endl;
        }
    }

    
    return 0;
}