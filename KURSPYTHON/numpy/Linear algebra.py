import numpy as np

# Mnożenie macierzy
a = np.ones((2, 3))
print("MACIERZ A: \n", a)
b = np.full((3, 2), 2)
print("MACIERZ B: \n" ,b)

c = np.matmul(a, b)
print("Wynik mnożenia A i B : \n", c)

# Macierze jednostkowe
d = np.identity(3)
print("Macierz jednostkowa: \n", d)

# Wyznacznik macierzy
e = np.linalg.det(d)
print("DET c: \n", e)

# min, max, suma
stats = np.array([[1, 2, 3], [4, 5, 6]])
print("MIN = ", np.min(stats))
print("Min for columns = ", np.min(stats, axis=1))
print("Max = ", np.max(stats))
print("Max for columns = ", np.max(stats, axis=1))
print("SUMA = ", np.sum(stats))
print("sum for columns = ", np.sum(stats, axis=1))
