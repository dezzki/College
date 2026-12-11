#include <iostream>
#include <string>
using namespace std;

void buildFailure(string pattern, int failure[]) {
    int m = pattern.length();
    failure[0] = 0;
    int k = 0;

    for (int i = 1; i < m; i++) {
        while (k > 0 && pattern[k] != pattern[i])
            k = failure[k - 1];
        if (pattern[k] == pattern[i])
            k++;
        failure[i] = k;
    }
}

void searchPattern(string text, string pattern) {
    int n = text.length();
    int m = pattern.length();
    int failure[m];
    buildFailure(pattern, failure);

    int q = 0;
    int count = 0;

    for (int i = 0; i < n; i++) {
        while (q > 0 && pattern[q] != text[i])
            q = failure[q - 1];
        if (pattern[q] == text[i])
            q++;
        if (q == m) {
            cout << "Pattern found at index " << i - m + 1 << endl;
            count++;
            q = failure[q - 1];
        }
    }

    if (count == 0)
        cout << "Pattern not found" << endl;
    else
        cout << "Total occurrences: " << count << endl;
}

int main() {
    string text, pattern;

    cout << "Enter the text: ";
    cin >> text;
    cout << "Enter the pattern: ";
    cin >> pattern;

    searchPattern(text, pattern);

    return 0;
}
