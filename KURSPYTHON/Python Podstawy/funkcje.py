
def print_me(liczba):
    print("TEST", end='')
    print(liczba)


def podziel(a,b=2):  ##b=2 to domyslna wartosc b
    return a/b


print_me(1)
print_me(2)
print_me(3)

wynik=podziel(1,9)
print(wynik)
wynik=podziel(6)
print(wynik)