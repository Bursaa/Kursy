#include <iostream>
#include <cmath>

using namespace std;
float kat;

int main()
{
    cout << "Podaj wartosc kata: " << endl;
    cin>>kat;

//Wartosci funkcji podane s¹ w radianach
    cout<<sin(kat*M_PI/180)<<endl;
    cout<<cos(kat*M_PI/180)<<endl;
    cout<<tan(kat*M_PI/180)<<endl;
    cout<<
    return 0;
}
