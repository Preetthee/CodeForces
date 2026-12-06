/*
Report 4 [Exception Handling and Templates]
1. Create a program that initializes an array of 5 integers. Ask the user to enter an index 
to access an element in the array. If the user enters an index out of bounds, throw an 
exception and catch it to display a message like "Array index out of bounds." Test this 
by entering indices within and outside the array bounds.
2. Create a class template Pair<T1, T2> that can hold two values of different types. 
Include member functions to get and set values, and display the pair.
*/

#include <iostream>
using namespace std;

int main() {
    int arr[5] = {10, 20, 30, 40, 50};
    int index;
    cout << "Enter index (0-4): ";
    cin >> index;
    try {
        if (index < 0 || index >= 5) {
            throw index;
        }
        cout << "Value at index " << index << " is " << arr[index] << endl;
    } catch (...) {
        cout << "Array index out of bounds." << endl;
    }

    return 0;
}

template <class T1, class T2>
class Pair {
    T1 first;
    T2 second;
public:
    Pair(T1 a, T2 b) {
        first = a;
        second = b;
    }
    void setFirst(T1 a) {
        first = a;
    }
    void setSecond(T2 b) {
        second = b;
    }
    T1 getFirst() {
        return first;
    }
    T2 getSecond() {
        return second;
    }
    void display() {
        cout << "First: " << first << ", Second: " << second << endl;
    }
};

int main2() {
    Pair<int, string> p(1, "Apple");
    p.display();
    p.setFirst(2);
    p.setSecond("Banana");
    p.display();
    return 0;
}