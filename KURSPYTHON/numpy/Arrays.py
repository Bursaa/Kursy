import numpy as np

a = np.array([2, 3, 7, 6])
print(a)

b = np.array([[1, 3, 6, 7, 3, 4, 7], [2, 4, 6, 4, 6, 9, 1]])
print(b)

# Get dimencions
print("A dimencions: ", a.ndim)

# Get shape
print("B shape: ", b.shape)

# Get Type
print("A Type: ", a.dtype)

# Get size
print("A itemsize: ", a.itemsize)

# Get a specyfic element
print("B element [1,3]: ", b[1, 3])

# Getting a specyfic row(wiersz)
print("B Second row: ", b[1, :])

# Getting a specyfic column(wiersz)
print("B Second column: ", b[:, 1])

# Getting few elements (startindex:endindex:stepsize)
print("B few elements: ", b[0, 1:4:2])

# Changing element
print("B before changing: ")
print(b)
b[1, 5] = 20
print("B after changing: ")
print(b)

# Changing column
print("B before changing: ")
print(b)
b[:, 5] = [5, 4]
print("B after changing: ")
print(b)





# 3D EXAPLE

c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(c)



