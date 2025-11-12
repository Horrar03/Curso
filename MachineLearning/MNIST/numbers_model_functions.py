import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
import os

def cargar_modelo(full_path):
    new_model = tf.keras.models.load_model(full_path)
    return new_model

def predecir_entrada(modelo, x_test, predictions):
    while True:
        try:
            n_str = input("Escribe un numero que quieras conocer su valor dentro de la lista (O deja en blanco para salir): ")
            if not n_str:
                break
            n = int(n_str)

            prediccion = np.argmax(predictions[n])
            print(f"El numero en la posicion {n} es: {prediccion}.")
            plt.imshow(x_test[n], cmap = plt.cm.binary)
            plt.show()

        except ValueError:
            print("Escribe un numero valido.")
        except IndexError:
            print(f"La entrada debe ser entre el numero 0 hasta {len(x_test) - 1 }.")
    return

if __name__ == "__main__":
    mnist = tf.keras.datasets.mnist # mnist es una base de datos de numeros escritos a mano 28 x 28, del numero 0 al numero 9

    (x_train, y_train), (x_test, y_test) = mnist.load_data()

    x_train = tf.keras.utils.normalize(x_train, axis = 1)
    x_test = tf.keras.utils.normalize(x_test, axis = 1)


    #Construccion del modelo
    model = tf.keras.models.Sequential()
    model.add(tf.keras.layers.Flatten())
    model.add(tf.keras.layers.Dense(2, activation='relu'))
    model.add(tf.keras.layers.Dense(2, activation='relu'))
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