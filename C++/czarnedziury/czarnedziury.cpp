#include<bits/stdc++.h>
#include<windows.h>
using namespace std;

//stale
long double h=1.05457180013;
long double k=1.3806485279;
long double o=5.67036713;
long double G=6.6740831;
long double c=299792458;

//wartosci
long double promien,temperatura,promieniowanie,masa,wk;

int main()
{
    h=h*pow(10,(-34));
    k=k*pow(10,(-23));
    o=o*pow(10,(-8));
    G=G*pow(10,(-11));

    for(;;)
    {
        temperatura=0;
        promien=0;
        promieniowanie=0;

        cout<<"Podaj mase(x*10^y kg):"<<endl;
        cout<<"x: "; cin>>masa;
        cout<<"y: "; cin>>wk;

        masa=masa*pow(10,wk);


        temperatura=(h*pow(c,3))/(8*M_PI*k*G*masa);
        promien=(2*G*masa)/pow(c,2);
        promieniowanie=o*4*M_PI*pow(promien,2)*pow(temperatura,4);

        cout<<"Temperatura: "<<temperatura<<" K"<<endl;
        cout<<"Promien: "<<promien<<" m"<<endl;
        cout<<"Promieniowanie: "<<promieniowanie<<" W"<<endl;
        Sleep(1000000);
        system("cls");
    }


return 0;
}
