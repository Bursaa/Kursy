#include <iostream>
#include <fstream>
using namespace std;

string imie, nazwisko;
int nrtel;
int main()
{
    cout << "Podaj imie:";            cin>>imie;
    cout << "Podaj nazwisko:";        cin>>nazwisko;
    cout << "Podaj numer telefonu:";  cin>>nrtel;

    fstream plik;
    plik.open("wizytowka.txt", ios::out | ios::app);
    plik<<imie<<endl;
    plik<<nazwisko<<endl;
    plik<<nrtel<<endl;
    plik.close();
    return 0;
}
