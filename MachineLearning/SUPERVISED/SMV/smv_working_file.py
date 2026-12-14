"""
W SMV chodzi o to ze znajduje sie linie( w R3 przlszczyzne itp) ktroa dziezli nasz zbior danych na 2
jesli sie nie da przechodzi sie za pomocą funkcji kernel na kolejny wymiar(np za pomocą funkcji z = x + y)
"""

import sklearn
from sklearn import datasets
from sklearn import svm
from sklearn import metrics
from sklearn.neighbors import KNeighborsClassifier
cancer = datasets.load_breast_cancer()

# print(cancer.feature_names)
# print(cancer.target_names)

x = cancer.data
y = cancer.target

x_train, x_test, y_train, y_test = sklearn.model_selection.train_test_split(x, y, test_size=0.2)
# print(x_train, y_train)

classes = ['malignant' 'benign']

#SMV implementation
clf_SMV = svm.SVC(kernel='linear', C=2) #linear = rodzaj kernelu, C=2 ilosc danych które mogą sie znaleźć w marginesie
clf_SMV.fit(x_train, y_train)
SMV_y_pred = clf_SMV.predict(x_test)
acc_SMV = metrics.accuracy_score(y_test, SMV_y_pred)

#KNN on same data
clf_KNN = KNeighborsClassifier(n_neighbors=9)
clf_KNN.fit(x_train, y_train)
KNN_y_pred = clf_KNN.predict(x_test)
acc_KNN = metrics.accuracy_score(y_test, KNN_y_pred)

print(" Using SMV: ", acc_SMV ,"\n" ,"Using KNN: ", acc_KNN )