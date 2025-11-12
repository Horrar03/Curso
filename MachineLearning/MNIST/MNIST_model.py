"""
Propósito del Modelo (Clasificación de Dígitos MNIST):

1. Fase de Entrenamiento:
   - Utiliza el dataset MNIST (imágenes 28x28 de dígitos escritos a mano del 0 al 9) 
     para entrenar un modelo Sequential de Keras.
   - El objetivo es que el modelo aprenda a clasificar la imagen de entrada en una de las 10 categorías (0 a 9).

2. Fase de Evaluación y Predicción:
   - El modelo entrenado se evalúa sobre el conjunto de prueba (x_test).
   - Se generan predicciones sobre x_test (la probabilidad de cada dígito).
   - El código interactivo final pide al usuario un índice 'n' (la "posición") del conjunto de prueba.
   - Muestra la **imagen real** en esa posición y la **predicción del modelo** 
     (el dígito con mayor probabilidad) para esa imagen, permitiendo la verificación visual.
"""
import tensorflow as tf
import matplotlib.pyplot as plt
import numpy as np
import os

mnist = tf.keras.datasets.mnist # mnist es una base de datos de numeros escritos a mano 28 x 28, del numero 0 al numero 9

(x_train, y_train), (x_test, y_test) = mnist.load_data()

x_train = tf.keras.utils.normalize(x_train, axis = 1)
x_test = tf.keras.utils.normalize(x_test, axis = 1)


#Construccion del modelo
model = tf.keras.models.Sequential()
model.add(tf.keras.layers.Flatten()) #Convierte la imagen del numero 28 x 28 a un vector de 1D, es decir 784
model.add(tf.keras.layers.Dense(64, activation='relu'))
model.add(tf.keras.layers.Dense(64, activation='relu'))
model.add(tf.keras.layers.Dense(10, activation='softmax'))

model.compile(optimizer= 'adam',
              loss = 'sparse_categorical_crossentropy',
              metrics = ['accuracy'])

#Entrenamiento del modelo
print("--Entrenamiento iniciado--")
model.fit(x_train, y_train, epochs = 3)
print("--Entrenamiento finalizado--")

val_loss, val_accu = model.evaluate(x_test, y_test)
print(f"Valores de perdida {val_loss}, valores de presicion: {val_accu}")

plt.imshow(x_train[0], cmap = plt.cm.binary)
plt.show()

DIR = os.path.join ('MachineLearning', 'MNIST')
MODEL_NAME = 'numbers_model.keras'
full_path = os.path.join(DIR, MODEL_NAME)
model.save(full_path)
print(f"Modelo guardado en {full_path}")

new_model = tf.keras.models.load_model(full_path)
predictions = new_model.predict([x_test])

print("Predictions: ", predictions)
while True:
    n = int(input("Escribe la posicion que quieras saber que numero es: "))
    if n == None:
            False
    else:
        print(f"Prediccion del numero: {np.argmax(predictions[n])}")
        plt.imshow(x_test[n], cmap = plt.cm.binary)
        plt.show()