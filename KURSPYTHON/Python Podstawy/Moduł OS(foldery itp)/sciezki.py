import os
path="pliki/01/dane.txt" #chcemy stworzyc takie cus
print(path)

dir_path=os.path.dirname(path)#pokazuje tylko to co przed ostatnim ukosnikiem
os.makedirs(dir_path) #tworzymy sciezke folderow
open(path, "w").close()







