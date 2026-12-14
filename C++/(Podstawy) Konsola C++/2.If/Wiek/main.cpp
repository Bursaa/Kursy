#include <iostream>

using namespace std;
int wiek;
int main()
{
    cout << "Ile masz lat?:";
    cin>>wiek;

    if(wiek<18)
       {cout<<"Jestes niepelnoletni i nie mozesz kandydowac na prezydenta";}
       else if((wiek>=18)&&(wiek<35))
        {cout<< "Jestes pe³noletni ale nie mozesz kandydowac na Prezydenta";}
        else
        { cout<< "Jestes pelnoletni i mozesz kandydowac na Prezydenta" ;}



    return 0;
}
