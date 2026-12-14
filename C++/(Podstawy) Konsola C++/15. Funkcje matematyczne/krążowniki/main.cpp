#include <iostream>
#include <cmath>

using namespace std;
int metal, krysztal, deuter,x;
double tab[3];

int main()
{
    cout << "Ile masz metalu: "; cin>>metal;
    cout << "Ile masz krysztalu: "; cin>>krysztal;
    cout << "Ile masz deuteru: "; cin>>deuter;

   if(metal<0 || krysztal<0 || deuter<0)
    cout<<"Niepoprawne dane"<<endl;

    tab[0]=floor(metal/20000);
    tab[1]=floor(krysztal/7000);
    tab[2]=floor(deuter/2000);

    for(int i=0; i<3; i++)
    {if(tab[i]<tab[i+1]) x=tab[i];}

    cout<<"Mozesz kupic "<<x<<" krazownikow"<<endl;





    return 0;
}
