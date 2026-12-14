#include <iostream>

using namespace std;

int a,h,P;
int main()
{
    cout << "Podaj podstawe trojkata(cm):";  cin>>a;
    cout<< "podaj wysokosc trojkata(cm):";   cin>>h;

    P=(a*h)/2;

    cout<<"Pole trojkata o podstawie rownej "<<a<<" cm"<<" i wysokosci rownej "<<h<<" cm"<< " wynosi "<<P<<" cm2"<< endl;
    return 0;
}
