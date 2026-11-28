#include <bits/stdc++.h>
using namespace std;
int main()
{
    ios::sync_with_stdio(false); //optimizacion en cpp
    cin.tie(NULL);
    int arr[5];
    int tamaño=size(arr);
    fill(arr,arr+5,0);
    for (int i=0;i<5; i++) cout << arr[i]<<" ";
    cout<< tamaño<<endl;
    return 0;
}
