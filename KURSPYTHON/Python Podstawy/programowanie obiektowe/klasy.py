class Calculator():
#     METODY MAGICZNE
    def __init__(self): #wykonuje sie w momencie tworzenia
        self.ostatni_wynik=None  #tworzenie zmiennej ostatni wynik
        print("init")
    def __del__(self):   #wynonuje sie w momencie usuwanie
        print("del")

    def __str__(self):   #wykonuje sie w momencie wywoływanie zmiennej calc w postaci  stringa
        return "hello"

    def __int__(self):  #wykonuje sie w momencie wywoływanie zmiennej calc w postaci int
        return 10

    def __len__(self): #wykonuje sie w momecie wywołania długosci klasy [len(nazwa_zmiennej)]
        return 5
#     FUNKCJE KLASY
    def dodaj(self,a,b):
        wynik= a+b
        self.ostatni_wynik=wynik
        print(wynik)
    def odejnmowanie(self,a,b):
        wynik= a-b
        self.ostatni_wynik = wynik
        print(wynik)



calc=Calculator()
calc.dodaj(10,10)
print(str(calc))
print(int(calc))


calcs=[[Calculator() for i in range(5)]for j in range(5)] #tworzenie macierzy 5x5 obiektu Calculator

calcs[1][0].dodaj(5,6)
calcs[1][0].odejnmowanie(9, 3)

calcs[2][1].dodaj(50,50)
calcs[2][1].odejnmowanie(67,18)

print("Ostatni wynik na kalkulatorze calcs[1][0] wynosi {}".format(calcs[1][0].ostatni_wynik))
print("Ostatni wynik na kalkulatorze calcs[2][1] wynosi {}".format(calcs[2][1].ostatni_wynik))


del calcs #usuwanie zmiennej calc
