import os
lista=os.listdir("C:/Windows")#po scieżce
print(lista)
lista=os.listdir("..") #katalog powyżej
print(lista)
lista=os.listdir(".") #ten katalog
print(lista)


#czy dana rzecz to katalog czy plik
for item in lista:
    if os.path.isfile(item):
        print("{} jest plikiem".format(item))
    elif os.path.isdir(item):
        print("{} jest folderem".format(item))
    else:
        print("{} nie jest plikiem ani folderem".format(item))

os.mkdir("pliki") #tworzenie folderu o nazwie"pliki"
os.rename("pliki","jakies rzeczy" ) #zmiana nazwy pliku/folderu
os.remove("jakies rzeczy") #usuwanie danego pliku
os.rmdir("jakies rzeczy") #usuwanie danego folderu
