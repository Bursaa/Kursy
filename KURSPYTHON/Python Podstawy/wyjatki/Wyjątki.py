
try:
    plik=open("test.txt","r")
    plik.write("hello")
    plik.close()
except FileNotFoundError as e: #jesli wywali błąd FIleNotFound to zapisze blad jako e i zrobii to co w instrukcji
    print("PLik nie istnieje, utworz plik")
    print(e)
except Exception as e: #jeśli wywali jakikolwiek błąd to zapisze błąd jako e oraz zrobi to co w instrukcji
    print("nieznany błąd")
    print(e)