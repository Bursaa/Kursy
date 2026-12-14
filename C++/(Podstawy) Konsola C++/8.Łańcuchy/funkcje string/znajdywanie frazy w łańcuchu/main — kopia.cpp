#include <iostream>

using namespace std;

int main()
{
string napis="Ala ma kota";
string szukana= "kot";

size_t pozycja=napis.find(szukana);


if(pozycja!=string::npos)
    cout<<"Znaleziono na pozycji: "<< pozycja;
else cout<<"NIe znaleziono!";

return 0;
}
