#include <iostream>

using namespace std;

int main()
{
    string wyraz;
    cout <<"Podaj wyraz: ";
    cin>>wyraz;

    int dlg=wyraz.length();

    for(int i=dlg-1; i>=0; i--)
    {
        cout<<wyraz[i];
    }

    return 0;
}
