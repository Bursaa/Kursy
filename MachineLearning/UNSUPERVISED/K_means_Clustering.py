"""
K_means_Cluttering polega na dzielieniu zbiru danych na k klas za pomocą losowych "srodkow_MASY" do których
robimy symetralna pomiedzy nimi, któa tworzy linie dzielącą zbior na k, zbiorów, potem liczymy srodek zbiorów
[średnie z każdego wymiaru](które powstały dzieki linii) i tam stawiamy "środki_MASY" and so on, aż srodki masy
zbiorów nie będą sie przesuwać. NIe potrzebujemy dzielić an test data i training data bo to unsupervised
Złożoność = ilosc_punków * k * iteracja * ilosć_wymiarów_punktów
"""

import numpy as np
import sklearn
from sklearn.preprocessing import scale
from sklearn.datasets import load_digits
from sklearn.cluster import KMeans
from sklearn import metrics

digits = load_digits()
data = scale(digits.data) #skalujemy liczby do liczb pomiędzy -1 a 1(zeby prszyspieszyc
y = digits.target

k = len(np.unique(y)) #ilosc grup(klas)

samples, features = data.shape # wielkosc tabeli naszych danych

print(samples, features)

# funkcja robiąca acc
def bench_k_means(estimator, name, data): #estimator = grupa(klasa)
    estimator.fit(data)
    print('%-9s\t%i\t%.3f\t%.3f\t%.3f\t%.3f\t%.3f\t%.3f'
          % (name, estimator.inertia_,
             metrics.homogeneity_score(y, estimator.labels_),
             metrics.completeness_score(y, estimator.labels_),
             metrics.v_measure_score(y, estimator.labels_),
             metrics.adjusted_rand_score(y, estimator.labels_),
             metrics.adjusted_mutual_info_score(y,  estimator.labels_),
             metrics.silhouette_score(data, estimator.labels_,
                                      metric='euclidean')))

clf = KMeans(n_clusters=k, init="random", n_init=20, max_iter=500 ) #init- jaki sposob wyboru poczatkowych srodkow, n_init- ilosc razy w jaki zaczniemy od innych srodkow(randomowych), max_iter- max iteracji przemieszczania srodkow grup
bench_k_means(clf, "l", data)