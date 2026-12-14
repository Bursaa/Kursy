import numpy as np

A = np.genfromtxt('data.txt', delimiter=',')
A = A.astype('int32')
print("A: \n", A)

# INDEXING
print("elements of A with are > 13: \n", A[A > 13])
print("Are element of A > 50? \n", A > 50)

# Index with a list
C = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print("ELEMENTS 1, 2, and 8 in C: \n", C[[1, 2, 8]])



