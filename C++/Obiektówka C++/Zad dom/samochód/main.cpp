#include <iostream>

using namespace std;

class Samochod
{
     public:

    //atrybuty
    string marka;
    string model;
    int rocznik;
    int przebieg;

    //metody
    void wczytaj()
    {
        cout<<"DODAWANIE NOWEGO SAMOCHODU DO BAZY"<<endl;
        cout<< "Podaj marke: "<<endl;    cin>>marka;
        cout<< "Podaj model: "<<endl;    cin>>model;
        cout<< "Podaj rocznik: "<<endl;  cin>>rocznik;
        cout<< "Podaj przebieg: "<<endl; cin>>przebieg;

    }
     void wypisz()
     {
         cout<<"Samochod: "<<marka<<" "<<model<<endl;
         cout<<"Rocznik: "<<rocznik<<endl;
         cout<<"Przebieg: "<<przebieg<<" km"<<endl;
     }


};

int main()
{
  Samochod s1;

  s1.wczytaj();
  s1.wypisz();

    return 0;
}
