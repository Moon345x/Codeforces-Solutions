#include <bits/stdc++.h>

#define el '\n'
using namespace std;

int r = 0;

void search(int node, unordered_map<int, pair<bool, vector<int>>> tree, int m, int cats){
    auto [b, v] = tree[node];
    if(b) cats++;
    else cats = 0;
    if(cats > m) return;

    for(int a: v){
        search(a, tree, m, cats);
    }

    if(v.empty()) r++;
}

int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n; cin >> n;
    int m; cin >> m;
    unordered_map<int, pair<bool, vector<int>>> tree;
    vector<int> adjacency[n];
    for (int i = 0; i < n; i++){
        cin >> tree[i + 1].first;
    }

    for (int i = 0; i < n-1; i++)
    {
        int x; cin >> x;
        int y; cin >> y;
        
    }
    search(1, tree, m, 0);
    cout << r << el;

    return 0;
}