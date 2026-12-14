#include <iostream>
#include <fstream>
#include <cstdlib>

using namespace std;

string imie, nazwisko;
int nrtel;
int main()
{
    fstream plik;
    plik.open("wizytowka.txt", ios::in);
    if(plik.good()==false)
    {
        cout<<"Plik nie istnieje";
        exit(0);
    }

    string linia;
    int nrlin=1;
    while(getline(plik,linia))
    {
        switch(nrlin)
        {
            case 1: imie=linia; break;
            case 2: nazwisko=linia; break;
            case 3: nrtel=atoi(linia.c_str()); break;
        }

        nrlin++;
    }

    plik.close();

    cout<<imie<<endl;
    cout<<nazwisko<<endl;
    cout<<nrtel<<endl;



    return 0;
}
