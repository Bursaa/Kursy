#include <iostream>
#include <cstdlib>
#include <time.h>
#include <stdio.h>
using namespace std;

int liczba, strzal, proba=0;
int main()
{
    cout << "Witaj! Pomyslalem sobie liczbe od 1 do 100" << endl;

    srand(time(NULL));
    liczba= rand()%100+1;

     while(strzal!=liczba)
{
    proba++;

cout<< "Zgadnij jaka( To twoja "<<proba<<" proba) :";
cin>>strzal;

if(strzal==liczba)
    cout<<"Udalo sie! Wygrywasz w "<<proba<<" probie"<<endl;
else if(strzal<liczba)
    cout<<"Za malo!"<<endl;
else if(strzal>liczba)
    cout<<"Za duzo!"<<endl;
}

getchar();
    return 0;
}
