#include <iostream>

using namespace std;

class event
{
    private:
    int day, month, year;
    int hour, minutes;
    string name;

    public:
    //konstruktor
    event(string="Brak",int=01,int=01,int=2015,int=12,int=00);
    //destruktor
    ~event();

    void load();
    void show();
};
