/*
Report 3 [Polymorphism]
1. Create a base class called Device with an attribute deviceName and a constructor that sets deviceName. Derive two classes from Device:
• Phone, which has additional attributes like phoneModel.
• Tablet, which has additional attributes like tabletModel.
Now, create a class called Phablet that inherits from both Phone and Tablet, resulting in a diamond structure. Use virtual inheritance for Device to avoid the diamond problem and ambiguity in accessing deviceName.
2. Create a program with an area function that is overloaded to calculate:
• The area of a circle (given the radius).
• The area of a rectangle (given length and width)
*/

#include <iostream>
#include <string>
using namespace std;

class Device {
protected:
    string deviceName;
public:
    Device(string name) {
        deviceName = name;
    }
};

class Phone : virtual public Device {
protected:
    string phoneModel;
public:
    Phone(string name, string model) : Device(name) {
        phoneModel = model;
    }
};

class Tablet : virtual public Device {
protected:
    string tabletModel;
public:
    Tablet(string name, string model) : Device(name) {
        tabletModel = model;
    }
};

class Phablet : public Phone, public Tablet {
public:
    Phablet(string name, string pModel, string tModel)
        : Device(name), Phone(name, pModel), Tablet(name, tModel) {}
    void show() {
        cout << "Device Name: " << deviceName << endl;
        cout << "Phone Model: " << phoneModel << endl;
        cout << "Tablet Model: " << tabletModel << endl;
    }
};

double area(double radius) {
    return 3.14159 * radius * radius;
}

int area(int length, int width) {
    return length * width;
}

int main() {
    Phablet p("MyPhablet", "P-Model", "T-Model");
    p.show();

    cout << "Area of circle: " << area(5.0) << endl;
    cout << "Area of rectangle: " << area(4, 6) << endl;

    return 0;
}