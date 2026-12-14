
f=open("plik.txt","w+") #otwarcie pliku
# r -odczyt
# r+ -odczyt, wpisywanie
# w -zapis, tworzenie pliku jesli nie istnieje, clearowanie pliku
# w+ -odczyt, wpisywanie,tworzenie pliku jesli nie istnieje, clearowanie plik

# przy a i a+ kursor jest na koncu
# a -wpisywanie,tworzenie pliku jesli nie istnieje,
# a+ -odczyt, wpisywanie,tworzenie pliku jesli nie istnieje,
for i in range(50):
    for j in range(50):
        f.write(str(0))
    f.write("\n")
#\ - znak nowej linii

print(f.read(6)) #wczytujemy 6 znaków
f.seek(6) #idziemy kursorem 6 znaków do przodu
f.readline() #wczytujemy całą jedna linie
f.readlines() # wczytujemy wszystkie linie(rozdzielone w tablicy)




f.close() #zamykamy plik