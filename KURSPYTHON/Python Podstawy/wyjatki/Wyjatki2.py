class TooColdException(Exception):
    def __init__(self,temp):
        super().__init__("Temperature {} is below absolute 0".format(temp))
    pass #nic nie robi



def celcuis_to_kelwin(temp):
    if temp<-273.15:
        raise TooColdException(temp) #wywołanie wyjątku
    return temp+273.15


print("W kelwinach:",celcuis_to_kelwin(float(input("Podaj temperature w stopniach celcjusza:"))),"K")
