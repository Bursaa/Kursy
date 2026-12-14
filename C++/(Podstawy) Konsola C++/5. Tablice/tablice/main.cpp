#include <iostream>

using namespace std;
float oceny[5],suma=0, srednia;
int main()
{
    for(int i=0; i<5; i++)
    {
        cout << endl<<  "Podaj "<<i+1<<" ocene: ";
        cin>>oceny[i];
        suma =suma+oceny[i];
    }
srednia= suma/5;
cout<<"srednia = "<<srednia<<endl;
    return 0;

}
