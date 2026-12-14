#include <iostream>

using namespace std;

float metry;

float ile_cali(float m)
{
    float cale=m*39.37;

    return cale;
}

float ile_jardow(float x);

void ile_mil(float y)
{
    cout<<"Mile: "<<y*0.0006213<<endl;
}


int main()
{
    cout <<"Podaj ile metrow:";
    cin>> metry;

    cout<<"Cale: "<<ile_cali(metry)<<endl;
    cout<<"Jardy: "<<ile_jardow(metry)<<endl;
    ile_mil(metry);

    return 0;
}






float ile_jardow(float x)
{
    return x*1.0936;
}
