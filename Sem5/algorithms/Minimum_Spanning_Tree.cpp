#include <iostream>
#include <algorithm>
using namespace std;

struct Edge {
    int u, v, w;
};

int parent[100];
Edge edges[100];

int find(int x) {
    if (parent[x] == x) {
        return x;
    }
    return find(parent[x]);
}

void unionSet(int x, int y) {
    int rootX = find(x);
    int rootY = find(y);
    if (rootX != rootY) {
        parent[rootX] = rootY;
    }
}

bool compare(Edge a, Edge b) {
    return a.w < b.w;
}

int main() {
    int n, e;
    cout << "Enter number of nodes and edges: ";
    cin >> n >> e;

    for (int i = 1; i <= n; i++) {
        parent[i] = i;
    }

    cout << "Enter edges (u v weight):" << endl;
    for (int i = 0; i < e; i++) {
        cin >> edges[i].u >> edges[i].v >> edges[i].w;
    }

    sort(edges, edges + e, compare);

    int mstWeight = 0;
    int edgeCount = 0;

    cout << "Edges included in MST:" << endl;
    for (int i = 0; i < e && edgeCount < n - 1; i++) {
        int rootU = find(edges[i].u);
        int rootV = find(edges[i].v);
        if (rootU != rootV) {
            cout << edges[i].u << " - " << edges[i].v << " (" << edges[i].w << ")" << endl;
            mstWeight += edges[i].w;
            unionSet(rootU, rootV);
            edgeCount++;
        }
    }

    cout << "Total weight of MST: " << mstWeight << endl;
    return 0;
}