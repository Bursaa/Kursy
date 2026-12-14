fruits=['apple', 'orange', 'pear', 'banana', 'apple', 'berry', 'strawberry']


if "apple" in fruits: ## jesli cos tam jest w fruits
    print("znaleziono jabłko")
else:
    print("nic nie znaleziono")

print("druga rzecz:")
liczba=float(input("Podaj liczbe:"))
if liczba!=10:
    print("liczba różna od 10")

elif liczba>20 and liczba<50:
    print("Liczba pomiedzy 20 a 50")

elif liczba==5:
    print("twoja liczba to 5")

print()
print("trzecia rzecz:")

lista=[4,7,1,9,5,6,7]

if not 3 in lista:
    print("3 nie ma w liscie")
else:
    print("3 jest w liscie")
