#include <cmath>
#include <cstdio>
#include <vector>
#include <iostream>
#include <algorithm>
using namespace std;

int main() {
    int rows;
    cin >> rows;
    int queries;
    cin >> queries;
    int** ar = new int*[rows];
    for(int i=0;i<rows;i++){
        int colms;
        cin >> colms;
        ar[i]=new int[colms];
        for(int j=0;j<colms;j++){
            cin >> ar[i][j];
        }
    }
    int** xr = new int*[queries];
    for(int i=0;i<queries;i++){
        xr[i]= new int[2];
        cin >> xr[i][0] >> xr[i][1];
    }
    for(int i=0;i<queries;i++){
        cout <<  ar[xr[i][0]][xr[i][1]] << endl;
    }
    return 0;
}
