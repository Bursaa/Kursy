#include <iostream>

using namespace std;


float srednia(float *tab, int ile)
{
    float suma=0;

    for(int i=0;i<ile; i++)
    {
        suma+=*tab;
        *tab=999;
        tab++;
    }

    return suma/ile;
}


int main()
{
    float tablica[3];
    tablica[0]= 3.5;
    tablica[1]= 1.3;
    tablica[2]= 2.7;

cout<<"Srednia tych liczb wynosi: "<<srednia(tablica,3)<<endl;
cout<<tablica[0]<<endl;
cout<<tablica[1]<<endl;
cout<<tablica[2]<<endl;
    return 0;
}
