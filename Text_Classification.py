"""
Sprawdzamy czy dana opinnia jest pozytywna czy negatywna ( 0- pozitive, 1-negative)
"""

import keras_preprocessing.sequence
import tensorflow as tf
from tensorflow import keras
import numpy as np

data = keras.datasets.imdb

(train_data, train_labels), (test_data, test_labels) = data.load_data(num_words=10000)
print(train_data)

# getting dictionary of meaning of data values
word_id = data.get_word_index()
word_id = {k: (v+3) for k, v in word_id.items()}

# dzielenie words na grupy
word_id["<PAD>"] = 0    # chcemy sprawić by wszystkie nazwy miały po taka sama ilosc znakow wiec to bedziemy doodawawc na konce za malych
word_id["<START>"] = 1
word_id["<UNK>"] = 2    # unknown
word_id["<UNUSED>"] = 3

reverse_word_id = dict([(value, key) for (key, value) in word_id.items()])


print(len(test_data[0]), len(test_data[1])) #rozne dlugoci

train_data = keras.preprocessing.sequence.pad_sequences(train_data, value=word_id["<PAD>"], padding="post", maxlen=250 ) #dodajemy 0 na końcu(post) do 250 znaków
test_data = keras.preprocessing.sequence.pad_sequences(test_data, value=word_id["<PAD>"], padding="post", maxlen=250 ) #dodajemy 0 na końcu(post) do 250 znaków

print(len(test_data[0]), len(test_data[1])) #te same dlugosci

#decoding to text
def decode_review(text):
    return " ".join([reverse_word_id.get(i, "?") for i in text])

print(decode_review(test_data[0]))

'''
#model
model = keras.Sequential()
model.add(keras.layers.Embedding(88000, 16))    # probuje porównać do siebie słowa(dane) co do znaczenia (max n=16 znaków w słowie)(łaczy je w grupy znaczeniowe}(przekazuje słowa jako wektory w n wymiarach)
model.add(keras.layers.GlobalAvgPool1D())    # putting our wectors to 1 dimentional wector
model.add(keras.layers.Dense(16, activation="relu"))    # getting AVG of 1D wectors
model.add(keras.layers.Dense(1, activation="sigmoid"))  # sigmoid - squishing values bettwen 0 and 1
model.summary()

#Włączanie modelu
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"]) #metrics- na co zwracamy uwage

#Training model
x_val = train_data[:10000] #validation data
x_train = train_data[10000:]
y_val = train_labels[:10000] #wszystko ponizej 10000
y_train = train_labels[10000:]

fitModel = model.fit(x_train, y_train, epochs=40, batch_size=512, validation_data=(x_val, y_val), verbose=1) #batch_size- ile pobiera danych na raz(bo nie zawsze mozemy pobrac caly plik) #epoch - ile razy zobaczy ten sam obraz(bo fit bierze losowo dane) zwieksza efektywanosc algorytmu
results = model.evaluate(test_data, test_labels)

print(results)

#saving model
model.save("model.h5")
'''


def review_encode(s):
    encoded = [1]
    for word in s:
        if word in word_id:
            encoded.append(word_id[word.lower()])
        else:
            encoded.append(2)
    return encoded
#loading model

model = keras.models.load_model("model.h5")

with open("text.txt", encoding="utf-8") as f:
    for line in f.readlines():
        nline = line.replace(", ", "").replace(".", "").replace("(", "").replace(")", ""). replace(":", "").replace("\"", "").strip().split(" ")
        encode = review_encode(nline)
        encode = keras.preprocessing.sequence.pad_sequences([encode], value=word_id["<PAD>"], padding="post", maxlen=250 ) #dodajemy 0 na końcu(post) do 250 znaków
        predict = model.predict(np.array(encode))
        print(line)
        print(encode)
        print(np.round(predict[0]))
"""
#prediting
test_review = test_data[0]
predict = np.round(model.predict(np.array([test_review])))

print("Review: ")
print(decode_review(test_review))
print("Prediction: " + str(predict[0]))
print("Actual: " + str(test_labels[0]))
"""