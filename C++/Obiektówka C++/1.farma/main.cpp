#include <iostream>

using namespace std;

//klasa tworzenie
class Zwierze
{
     //okreœlenie dostêpnoœci metod i atrybutów
    public:

    //atrybuty
    string gatunek;
    string imie;
    int wiek;

    //metody
    void dodaj_zwierze()
    {
        cout<<" DODAWANIE NOWEGO ZWIERZECIA DO BAZY: "<<endl;
        cout<<" Podaj gatunek: "; cin>>gatunek;
        cout<<" Podaj imie: ";    cin>>imie;
        cout<<" Podaj wiek: ";    cin>>wiek;
    }
    void daj_glos()
    {
        if(gatunek=="kot") cout<<imie<<" lat "<<wiek<<": Miau!";
        else if(gatunek=="koza") cout<<imie<<" lat "<<wiek<<": Beee!";
        else if(gatunek=="pies") cout<<imie<<" lat "<<wiek<<": Hau!";
        else if(gatunek=="krowa") cout<<imie<<" lat "<<wiek<<": Muuu!";
        else cout<<"Nieznany gatunek! Moze jakies UFO?";
    }



};

int main()
{
    //dodanie obiektu z1 o klasie Zwierze
    Zwierze z[1000];
    z[0].dodaj_zwierze();
    z[0].daj_glos();


    return 0;
}
