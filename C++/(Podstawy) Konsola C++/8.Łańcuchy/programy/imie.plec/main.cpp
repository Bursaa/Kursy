#include <iostream>

using namespace std;

string plec;
int main()
{
    string imie;
    cout<<"Podaj imie: ";
    cin>> imie;

     int dlugosc= imie.length();

     if(imie[dlugosc-1]=='a')
     {
         plec="kobieta";
     }

    else {plec="mezczyzna";}

cout<<"Twoja plec to: "<<plec<<endl;




    return 0;
}
