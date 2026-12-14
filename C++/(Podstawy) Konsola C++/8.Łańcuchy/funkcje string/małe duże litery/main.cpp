#include <iostream>
#include <string>
#include <algorithm>

using namespace std;

int main()
{
string a="Ala ma kota";
transform(a.begin(), a.end(), a.begin(), ::toupper );
cout<<a<<endl;
transform(a.begin(), a.end(), a.begin(), ::tolower);
cout<<a<<endl;

    return 0;
}
