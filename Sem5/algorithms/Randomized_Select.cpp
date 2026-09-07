#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;

int partition(int arr[], int low, int high) {
    int pivotIndex = low + rand() % (high - low + 1);
    swap(arr[pivotIndex], arr[high]);
    int pivot = arr[high];
    int i = low - 1;
    for (int j = low; j < high; j++) {
        if (arr[j] < pivot) {
            i++;
            swap(arr[i], arr[j]);
        }
    }
    swap(arr[i + 1], arr[high]);
    return i + 1;
}

int randomizedSelect(int arr[], int low, int high, int k) {
    if (low == high) {
        return arr[low];
    }
    int pi = partition(arr, low, high);
    int rank = pi - low + 1;
    if (k == rank) {
        return arr[pi];
    }
    else if (k < rank) {
        return randomizedSelect(arr, low, pi - 1, k);
    }
    else {
        return randomizedSelect(arr, pi + 1, high, k - rank);
    }
}

int main() {
    srand(time(0));
    int n, i;
    cout << "Enter the number of elements: ";
    cin >> n;
    int arr[n];
    cout << "Enter the elements: ";
    for (int j = 0; j < n; j++) {
        cin >> arr[j];
    }
    cout << "Enter the value of i: ";
    cin >> i;
    cout << "The " << i << "th smallest element is: " << randomizedSelect(arr, 0, n - 1, i) << endl;
    return 0;
}