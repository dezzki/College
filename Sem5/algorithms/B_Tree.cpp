#include <iostream>
using namespace std;

class BTreeNode {
    int *keys;
    int t;
    BTreeNode **children;
    int n;
    bool leaf;

public:
    BTreeNode(int degree, bool isLeaf) {
        t = degree;
        leaf = isLeaf;
        keys = new int[2 * t - 1];
        children = new BTreeNode *[2 * t];
        n = 0;
    }

    void insertNonFull(int key) {
        int i = n - 1;
        if (leaf) {
            while (i >= 0 && keys[i] > key) {
                keys[i + 1] = keys[i];
                i--;
            }
            keys[i + 1] = key;
            n++;
        } else {
            while (i >= 0 && keys[i] > key)
                i--;
            if (children[i + 1]->n == 2 * t - 1) {
                splitChild(i + 1, children[i + 1]);
                if (keys[i + 1] < key)
                    i++;
            }
            children[i + 1]->insertNonFull(key);
        }
    }

    void splitChild(int i, BTreeNode *child) {
        BTreeNode *newNode = new BTreeNode(child->t, child->leaf);
        newNode->n = t - 1;
        for (int j = 0; j < t - 1; j++)
            newNode->keys[j] = child->keys[j + t];
        if (!child->leaf) {
            for (int j = 0; j < t; j++)
                newNode->children[j] = child->children[j + t];
        }
        child->n = t - 1;
        for (int j = n; j >= i + 1; j--)
            children[j + 1] = children[j];
        children[i + 1] = newNode;
        for (int j = n - 1; j >= i; j--)
            keys[j + 1] = keys[j];
        keys[i] = child->keys[t - 1];
        n++;
    }

    void traverse() {
        int i;
        for (i = 0; i < n; i++) {
            if (!leaf)
                children[i]->traverse();
            cout << keys[i] << " ";
        }
        if (!leaf)
            children[i]->traverse();
    }

    BTreeNode *search(int key) {
        int i = 0;
        while (i < n && key > keys[i])
            i++;
        if (i < n && keys[i] == key)
            return this;
        if (leaf)
            return NULL;
        return children[i]->search(key);
    }

    friend class BTree;
};

class BTree {
    BTreeNode *root;
    int t;

public:
    BTree(int degree) {
        root = NULL;
        t = degree;
    }

    void traverse() {
        if (root != NULL)
            root->traverse();
    }

    BTreeNode *search(int key) {
        if (root == NULL)
            return NULL;
        return root->search(key);
    }

    void insert(int key) {
        if (root == NULL) {
            root = new BTreeNode(t, true);
            root->keys[0] = key;
            root->n = 1;
        } else {
            if (root->n == 2 * t - 1) {
                BTreeNode *newRoot = new BTreeNode(t, false);
                newRoot->children[0] = root;
                newRoot->splitChild(0, root);
                int i = 0;
                if (newRoot->keys[0] < key)
                    i++;
                newRoot->children[i]->insertNonFull(key);
                root = newRoot;
            } else {
                root->insertNonFull(key);
            }
        }
    }
};

int main() {
    BTree tree(3);
    int values[] = {10, 20, 5, 6, 12, 30, 7, 17};

    for (int i = 0; i < 8; i++)
        tree.insert(values[i]);

    cout << "Traversal of the B-Tree: ";
    tree.traverse();
    cout << endl;

    int queries[] = {6, 15};
    for (int i = 0; i < 2; i++) {
        if (tree.search(queries[i]) != NULL)
            cout << queries[i] << " is present in the tree" << endl;
        else
            cout << queries[i] << " is not present in the tree" << endl;
    }

    return 0;
}
