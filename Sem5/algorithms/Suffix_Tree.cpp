#include <iostream>
#include <string>
#include <map>
#include <vector>
#include <algorithm>
using namespace std;

struct Node {
    map<char, Node *> children;
    int start;
    int length;
    int suffixIndex;

    Node() {
        start = -1;
        length = 0;
        suffixIndex = -1;
    }
};

string text;
Node *root = new Node();

void insertSuffix(int suffixStart) {
    int n = text.length();
    int offset = 0;
    Node *cur = root;

    while (suffixStart + offset < n) {
        char c = text[suffixStart + offset];

        if (cur->children.find(c) == cur->children.end()) {
            Node *leaf = new Node();
            leaf->start = suffixStart + offset;
            leaf->length = n - (suffixStart + offset);
            leaf->suffixIndex = suffixStart;
            cur->children[c] = leaf;
            return;
        }

        Node *next = cur->children[c];
        int k = 0;
        while (k < next->length && suffixStart + offset + k < n &&
               text[next->start + k] == text[suffixStart + offset + k])
            k++;

        if (k == next->length) {
            cur = next;
            offset += k;
        } else if (suffixStart + offset + k == n) {
            Node *mid = new Node();
            mid->start = next->start;
            mid->length = k;
            mid->suffixIndex = suffixStart;
            next->start += k;
            next->length -= k;
            mid->children[text[next->start]] = next;
            cur->children[c] = mid;
            return;
        } else {
            Node *mid = new Node();
            mid->start = next->start;
            mid->length = k;
            next->start += k;
            next->length -= k;
            mid->children[text[next->start]] = next;
            cur->children[c] = mid;

            Node *leaf = new Node();
            leaf->start = suffixStart + offset + k;
            leaf->length = n - (suffixStart + offset + k);
            leaf->suffixIndex = suffixStart;
            mid->children[text[leaf->start]] = leaf;
            return;
        }
    }

    cur->suffixIndex = suffixStart;
}

void collectPositions(Node *node, string pattern, vector<int> &positions) {
    if (node->suffixIndex != -1) {
        if (text.compare(node->suffixIndex, pattern.length(), pattern) == 0)
            positions.push_back(node->suffixIndex);
    }

    for (map<char, Node *>::iterator it = node->children.begin(); it != node->children.end(); it++)
        collectPositions(it->second, pattern, positions);
}

int main() {
    cout << "Enter the text: ";
    cin >> text;

    for (int i = 0; i < (int)text.length(); i++)
        insertSuffix(i);

    string pattern;
    cout << "Enter the pattern: ";
    cin >> pattern;

    int m = pattern.length();
    Node *cur = root;
    int p = 0;
    bool found = true;

    while (p < m) {
        char c = pattern[p];

        if (cur->children.find(c) == cur->children.end()) {
            found = false;
            break;
        }

        Node *next = cur->children[c];
        int k = 0;
        while (k < next->length && p + k < m && text[next->start + k] == pattern[p + k])
            k++;

        if (k < next->length && p + k < m) {
            found = false;
            break;
        }

        p += k;
        cur = next;
    }

    if (!found) {
        cout << "Pattern not found in the text" << endl;
        return 0;
    }

    vector<int> positions;
    collectPositions(cur, pattern, positions);
    sort(positions.begin(), positions.end());

    if (positions.empty()) {
        cout << "Pattern not found in the text" << endl;
    } else {
        cout << "Pattern found at position(s): ";
        for (int i = 0; i < (int)positions.size(); i++)
            cout << positions[i] << " ";
        cout << endl;
    }

    return 0;
}
