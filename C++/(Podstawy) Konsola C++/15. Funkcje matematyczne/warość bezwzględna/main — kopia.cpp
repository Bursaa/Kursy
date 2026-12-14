#include <iostream>
#include <cmath>

int x=31 ,r,d,o1,o2;

using namespace std;

int main()
{
    cout << "(1947-2014)Ile razy LA Lakers wystapila w finale NBA " << endl;
    cout<<"Rick: "; cin>>r;
    cout<<"Daryl: "; cin>>d;
    o1=abs(x-r);
    o2=abs(x-d);
    if (o1>o2) cout<<"Wygral Rick"<<endl;
    else if (o1<o2) cout<< "Wygral Daryl"<<endl;
    else if (o1=o2) cout<<"Remis!"<<endl;

    return 0;
}
