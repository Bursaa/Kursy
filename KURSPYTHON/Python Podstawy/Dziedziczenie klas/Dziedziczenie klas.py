class Parent():
    def __init__(self):
        print("Parent.init")
    def parent(self):
        print("Parent.parent")
    def poke(self):
        print("Parent.poke")
class Child(Parent): #dzięku dziedziczeniu z funkcji parent dziedziczymy wszytskie funkcje z rodzica
    def __init__(self):
        super().__init__() #wykonuje sie funkcja init klasy z której dziedziczymy
        print("child.init" )
    def poke(self):
        super().poke()
        print("child.poke")

child=Child()
child.poke()
child.parent()