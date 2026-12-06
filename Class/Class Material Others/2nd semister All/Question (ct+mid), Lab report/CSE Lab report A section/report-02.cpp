/*
Report 2 [Friend Function] 
1. Write three classes: ClassX, ClassY, and ClassZ, each containing a private integer 
member. Implement a single friend function that has access to the private members 
of all three classes and finds the maximum value among them. 
2. Define a class Student with private members for name, roll number, and marks. 
Implement a copy constructor to copy the details of one student object to another. 
Write a destructor to display a message when the object is destroyed. Test this by 
creating a Student object and copying it to another. 
*/

#include <iostream>
#include <string>
using namespace std;

class ClassY;
class ClassZ;

class ClassX {
    int x;
public:
    ClassX(int a) { x = a; }
    friend int maxValue(ClassX, ClassY, ClassZ);
};

class ClassY {
    int y;
public:
    ClassY(int b) { y = b; }
    friend int maxValue(ClassX, ClassY, ClassZ);
};

class ClassZ {
    int z;
public:
    ClassZ(int c) { z = c; }
    friend int maxValue(ClassX, ClassY, ClassZ);
};

int maxValue(ClassX a, ClassY b, ClassZ c) {
    if (a.x >= b.y && a.x >= c.z) return a.x;
    else if (b.y >= a.x && b.y >= c.z) return b.y;
    else return c.z;
}

class Student {
    string name;
    int roll;
    int marks;
public:
    Student(string n, int r, int m) {
        name = n;
        roll = r;
        marks = m;
    }
    Student(const Student &s) {
        name = s.name;
        roll = s.roll;
        marks = s.marks;
    }
    ~Student() {
        cout << "Object destroyed: " << name << endl;
    }
    void show() {
        cout << name << " " << roll << " " << marks << endl;
    }
};

int main() {
    ClassX a(5);
    ClassY b(8);
    ClassZ c(3);
    cout << "Max value: " << maxValue(a, b, c) << endl;

    Student s1("Sara", 2, 88);
    Student s2 = s1;
    s1.show();
    s2.show();

    return 0;
}