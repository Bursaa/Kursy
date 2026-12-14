import numpy as np

# all 0s matrix
A = np.zeros((2, 3))
print("A: ")
print(A)

# All 1s matrix
B = np.ones((2, 2, 2))
print("B: ")
print(B)

# Any other number
C = np.full((4, 3), 99)
print("C: ")
print(C)

# creating array like any existing array and filling it with 5s
print(" array like A filled with 5s: ")
print(np.full_like(A, 5))

# random decimal num
print("D: ")
D = np.random.rand(4, 2)
print(D)

# Random int values
print("E: ")
E = np.random.randint(low=2, high=15, size=(2, 5))
print(E)

# Repeat an array
arr = np.array([[1, 2, 3]])
r1 = np.repeat(arr, 3, axis=0)
print(r1)

# Some kind of matrix
print("MACIERZ JAKAŚ TAM: ")
array = np.ones((5, 5))
z = np.zeros((3,3))
z[1, 1] = 9
array[1:4, 1:4] = z
print(array)

# Copying array
print("COPYING :")
a = np.array([1, 2, 3])
b = a.copy()
b[0] = 100
print(a,"\n", b)

# math
a += 2
print("a: \n", a)

a *= 2
print("a: \n", a)

print("COS: \n", np.cos(a))










