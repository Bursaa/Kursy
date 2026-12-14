import numpy as np

before = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print("Before: \n", before)

after = before.reshape((4, 2))
print("AFTER: \n", after)

# układanie wektorów pionowo w stosy

v1 = np.array([1, 2, 3, 4])
v2 = np.array([5, 6, 7, 8])

stos = np.vstack([v1, v2, v2, v1])
print("STOS pionowy: \n", stos)

# układanie wektorów poziomo w stosy

h1 = np.ones((2, 4))
h2 = np.zeros((2, 2))

stos = np.hstack([h1, h2])
print("STOS poziomy: \n", stos)
