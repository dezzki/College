#include <iostream>
using namespace std;

int main() {
    int n, e;
    cout << "Enter number of nodes and edges: ";
    cin >> n >> e;

    int u[100], v[100], w[100];
    cout << "Enter edges (u v weight):" << endl;
    for (int i = 0; i < e; i++) {
        cin >> u[i] >> v[i] >> w[i];
    }

    int src;
    cout << "Enter source node: ";
    cin >> src;

    int dist[100];
    for (int i = 1; i <= n; i++) {
        dist[i] = 99999;
    }
    dist[src] = 0;

    for (int i = 1; i <= n - 1; i++) {
        for (int j = 0; j < e; j++) {
            if (dist[u[j]] + w[j] < dist[v[j]]) {
                dist[v[j]] = dist[u[j]] + w[j];
            }
        }
    }

    cout << "Shortest distances from node " << src << ":" << endl;
    for (int i = 1; i <= n; i++) {
        if (dist[i] == 99999) {
            cout << "Node " << i << ": unreachable" << endl;
        }
        else {
            cout << "Node " << i << ": " << dist[i] << endl;
        }
    }

    return 0;
}