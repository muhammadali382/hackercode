

// Write your Student class here
class Student{
    private:
    int* ar;
    int size;
    public:
    Student(){
        size =5;
        ar=new int[size];
    }
    void input(){
        for(int i=0;i<size;i++){
            cin >> ar[i];
        }
    }
    int calculateTotalScore(){
        int sum=0;
        for(int i=0;i<size;i++){
            sum+=ar[i];
        }
        return sum;
    }
};
