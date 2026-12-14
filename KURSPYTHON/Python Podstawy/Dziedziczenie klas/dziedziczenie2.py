class Person():
    def __init__(self,name):
        self.name=name
        self.surname="Kwiatkowski"
        self.age=25
class Employee(Person):
    def __init__(self,position):
        super().__init__("Wojtek")
        self.position=position
        self.specialization="Python"
class Client(Person):
    def __init__(self, name):
        super().__init__(name) #name przekazane do funkcji init clasy Person
        self.order="website"


pracownik1=Employee("Programmer") #argumenty podane podczas tworzenia zmiennej o danej klasie sa przekazywane do init
print(pracownik1.name)
print(pracownik1.position)

print()

pracownik2=Employee("Designer")
print(pracownik2.name)
print(pracownik2.position)

print()

klient=Client("Marta")
print(klient.name)
print(klient.order)