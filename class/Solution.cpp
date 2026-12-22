#include <iostream>
#include <sstream>
using namespace std;

class Student{
    private:
    int age;
    int standard;
    string x;
    string y;
    public:
    void set_age(int age){
        this->age=age;
    }
    void set_standard(int standard){
        this->standard=standard;
    }
    void set_first_name(string x){
        this->x=x;
    }
    void set_last_name(string y){
        this->y=y;
    }
    int get_age(){ return age;}
    int get_standard(){ return standard;}
    string get_first_name(){ return x;}
    string get_last_name(){ return y;}
    // void to_string(){
    //     cout << age << "," << x << "," << y << "," << standard << endl;
    // }
    friend ostream& operator<<(ostream& ot, const Student& a){
        ot << a.age << "," << a.x << "," << a.y << "," << a.standard << endl;
        return ot;
    }
};

int main() {
    int age, standard;
    string first_name, last_name;
    
    cin >> age >> first_name >> last_name >> standard;
    
    Student st;
    st.set_age(age);
    st.set_standard(standard);
    st.set_first_name(first_name);
    st.set_last_name(last_name);
    
    cout << st.get_age() << "\n";
    cout << st.get_last_name() << ", " << st.get_first_name() << "\n";
    cout << st.get_standard() << "\n";
    cout << "\n";
    cout << st;
    
    return 0;
}
