#include <iostream>
#include "pytanie.h"
#include <fstream>
#include <algorithm>
#include <cstdlib>
using namespace std;

    void pytanie::wczytaj()
    {
        fstream plik;
        plik.open("quiz.txt", ios::in);
        if(plik.good()==false)
        {
            cout<<"Nie udalo sie otworzyc pliku";
            exit(0);
        }

     int nr_linii=(nr_pytania-1)*6+1;
     int aktualny_nr=1;
     string linia;

     while(getline(plik,linia))
     {
         if(aktualny_nr==nr_linii)    tresc=linia;
         if(aktualny_nr==nr_linii+1)   a=linia;
         if(aktualny_nr==nr_linii+2)   b=linia;
         if(aktualny_nr==nr_linii+3)   c=linia;
         if(aktualny_nr==nr_linii+4)   d=linia;
         if(aktualny_nr==nr_linii+5)   poprawna=linia;
         aktualny_nr++;
     }
    plik.close();
    }



    void pytanie::zadaj()
    {
      cout<<endl<<tresc<<endl;
      cout<<"A."<<a<<endl;
      cout<<"B."<<b<<endl;
      cout<<"C."<<c<<endl;
      cout<<"D."<<d<<endl;
      cout<<"-------------------------"<<endl;
      cout<<endl<<"Odpowiedz: ";
      cin>>odp;
      transform(odp.begin(), odp.end(), odp.begin(), ::tolower);
    }




    void pytanie::sprawdz()
    {
       if(odp==poprawna) punkt=1;
       else punkt=0;

    }
