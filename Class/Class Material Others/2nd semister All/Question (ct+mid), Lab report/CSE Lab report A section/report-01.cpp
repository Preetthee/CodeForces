/*
Report 1 [Constructor and Destructor] 
1. Create a class Box with private data members' length, width, and height. Implement 
a default constructor to initialize these members to 0. Write a program to create an 
object of the Box class and display the values of its members. 
2. Create a class Circle with a private data member radius. Implement a parameterized 
constructor that initializes the radius with the given value. Write a program that 
calculates and displays the area of the circle. 
*/

#include <iostream>
using namespace std;

class Box {
private:
    int length;
    int width;
    int height;
public:
    Box() {
        length = 0;
        width = 0;
        height = 0;
    }
    void display() {
        cout << "Length: " << length << endl;
        cout << "Width: " << width << endl;
        cout << "Height: " << height << endl;
    }
};

class Circle {
private:
    double radius;
public:
    Circle(double r) {
        radius = r;
    }
    void area() {
        double a = 3.14159 * radius * radius;
        cout << "Area of circle: " << a << endl;
    }
};

int main() {
    Box b;
    b.display();

    Circle c(5);
    c.area();

    return 0;
}