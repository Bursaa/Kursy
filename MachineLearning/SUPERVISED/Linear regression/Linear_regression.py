"""
LInear Regression - znajdowanie linii trendu dla danych w wielu wymiarach
"""

import tensorflow
import keras
import sklearn
from sklearn import linear_model
from sklearn.utils import shuffle
import pandas as pd
import numpy as np
import matplotlib.pyplot as pyplot
import pickle
from matplotlib import style

data = pd.read_csv('student-mat.csv', sep=';')

data = data[["G1", "G2", "G3", "studytime", "failures", "absences"]]

predict = "G3" #what we wanna predict by using other values(G1 G2 faliures itp)

X = np.array(data.drop([predict], 1)) #our training data data without G3
Y = np.array(data[predict])
x_train, x_test, y_train, y_test = sklearn.model_selection.train_test_split(X, Y, test_size=0.1)
"""""
# Training 
best = 0.9756
while best < 0.975:
    x_train, x_test, y_train, y_test = sklearn.model_selection.train_test_split(X,Y, test_size = 0.1)

    linear = linear_model.LinearRegression()

    linear.fit(x_train, y_train)
    acc = linear.score(x_test, y_test)
    if acc > best:
        best = acc
        with open("studentmodel.pickle", "wb") as f:
            pickle.dump(linear, f)

print("BEST : ", best)
"""

pickle_in = open("studentmodel.pickle", "rb")
linear = pickle.load(pickle_in)

print("Co: \n", linear.coef_)
print("Inter: \n", linear.intercept_)

predicted = linear.predict(x_test)

for x in range(len(predicted)):
     print(predicted[x], x_test[x], y_test[x])

#showing data on xy plot
p = "failures"
style.use("ggplot")
pyplot.scatter(data[p], data["G3"])
pyplot.xlabel(p)
pyplot.ylabel("Final grade")
pyplot.show()