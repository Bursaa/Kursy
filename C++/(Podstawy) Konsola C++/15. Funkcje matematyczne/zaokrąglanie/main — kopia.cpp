#include <iostream>
#include <cmath>

using namespace std;

float liczba;

int main()
{

    cout << "Podaj liczbe: ";
    cin>> liczba;
     //Zaokr¹glanie
   cout<<round(liczba)<<endl;

   //Zaokr¹glanie w górê
    cout<<ceil(liczba)<<endl;

    //Zaokr¹glanie w dó³
    cout<<floor(liczba)<<endl;

    // obcinanie po przecinku
    cout<<trunc(liczba)<<endl;

    return 0;
}
