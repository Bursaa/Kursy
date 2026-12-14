#include <iostream>
#include <cstdlib>
#include <fstream>
#include <algorithm>
#include <string>



using namespace std;
string temat,nick;
string tresc[5];
string odpA[5], odpB[5],odpC[5],odpD[5];
string poprawna[5];
string odp;
int pkt=0;

int main()
{
    int nrlin=1, nrpyt=0;
    string linia;

    fstream plik;
    plik.open("quiz.txt",ios::in);
    if(plik.good()==false)
    {
        cout<<"Nie istnieje taki plik"<<endl;
        exit(0);
    }

      while(getline(plik,linia))
    {
        switch(nrlin)
        {
            case 1: temat=linia;                  break;
            case 2: nick=linia;                   break;
            case 3: tresc[nrpyt]= linia;          break;
            case 4: odpA[nrpyt]= linia;           break;
            case 5: odpB[nrpyt]= linia;           break;
            case 6: odpC[nrpyt]= linia;           break;
            case 7: odpD[nrpyt]= linia;           break;
            case 8: poprawna[nrpyt]= linia;       break;
}
        if(nrlin==8) { nrlin=2; nrpyt++;}
       nrlin++;
    }

    plik.close();

     for(int i=0; i<=4; i++)
    {
        cout<<endl<<tresc[i]<<endl;
        cout<<"A. "<<odpA[i]<<endl;
        cout<<"B. "<<odpB[i]<<endl;
        cout<<"C. "<<odpC[i]<<endl;
        cout<<"D. "<<odpD[i]<<endl;

        cout<<"Twoja odpowiedz: ";
        cin>>odp;

        transform(odp.begin(), odp.end(), odp.begin(), ::tolower);

        if (odp==poprawna[i])
        {cout<<"Dobra odpowiedz!"<< endl;
        pkt++; }
        else {cout<<" Bledna odpowiedz! Brak punktu! Poprawna odpowiedz: "<<poprawna[i]<<endl;}
    }

    cout<<"Koniec quizu. Zdobyte punkty: "<<pkt;

    return 0;
}
