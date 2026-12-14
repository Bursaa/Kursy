#include <iostream>
#include <cmath>

using namespace std;

int ile;
float suma=0,srednia,m;

int main()
{
cout<<"Podaj ile liczb: ";
cin>> ile;

float tab[ile],roznica[ile];

for(int i=0; i<ile; i++)
{
    cout<<"Podaj liczbe "<<i+1<<": ";
    cin>>tab[i];
    suma+=tab[i];
}
srednia=suma/ile;

 for(int i=0; i<ile; i++)
{
    roznica[i]=abs(tab[i]-srednia);
}

 m=roznica[0];


 for(int i=1; i<ile; i++)
{
    if(m>roznica[i]) m=roznica[i];
}
cout<<"Srednia= "<<srednia<<endl;
cout<<"Najblizsza sredniej jest liczba: "<<m;



    int spojnik=0;
    for(int i=0; i<ile; i++)
    {

       if(tab[i]==tab[i-1]);
       else if(m==roznica[i])
       {
           if(spojnik>0) cout << " oraz ";
           cout << tab[i];
           spojnik++;
       }

    }

    return 0;
}
