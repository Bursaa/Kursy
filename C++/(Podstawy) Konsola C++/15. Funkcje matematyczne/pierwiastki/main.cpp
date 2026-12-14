#include <iostream>
#include <cmath>

using namespace std;

float x_1,y_1,x_2,y_2,d;

int main()
{
    //Pierwiastek 3 stopnia
    cout<<cbrt(27)<<endl;

    //Pierwiastek dowolnego stopnia
    cout<< pow(16,0.25)<<endl;


    cout << "Podaj A(x1, y1): " << endl;
    cin>>x_1>>y_1;
     cout << "Podaj B(x2, y2): " << endl;
    cin>>x_2>>y_2;

   //Pierwiastek 2 stopnia
    d=sqrt(pow(x_2-x_1,2)+pow(y_2-y_1,2));
    cout<<"Odleg³oœæ(A,B): "<<d<<endl;
    return 0;
}
