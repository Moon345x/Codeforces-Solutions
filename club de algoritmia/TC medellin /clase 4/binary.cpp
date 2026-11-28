//
// Created by juanes on 3/07/26.
//
#include <bits/stdc++.h>
using namespace std;
int bynarysearch(vector<int> nums,int target) {

    int l=-1;
    int r=nums.size();
    while(l+1<r){
        int mid=l+ (r-l)/2;
        if(nums[mid]>= target) r=mid;
        else l=mid;
    }
    if(r<nums.size() && nums[r]== target) return r;
    return -1;

}
int main()
{
    ios::sync_with_stdio(false); //optimizacion en cpp
    cin.tie(NULL);
    vector<int> v;
    int n;
    int target;
    cin >> n;
    cin >>target;
    for (int i = 0; i < n; i++) {
        int line;
        cin>> line;
        v.push_back(line);
    }
    int indice1=bynarysearch(v,target);
    if (indice1<0) cout<<"no encontrado";
    else cout<<(v[indice1]);
    return 0;
}
// otro ejemplo de binary 
int mySqrt(int x) {
    int l = -1, r = x;
    
    while (l + 1 < r) {
        int mid = l + (r - l) / 2; // Optimizado para evitar desbordamiento en (l+r)
        
        // Uso de 1LL para castear la multiplicación a 'long long'
        if (1LL * mid * mid <= x) { 
            l = mid;
        } else {
            r = mid;
        }
    }
    
    return l;
}