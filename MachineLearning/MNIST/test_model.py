import numbers_model_functions as num_model
import tensorflow as tf

full_path = 'MachineLearning/MNIST/numbers_model.keras'

(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

x_test = tf.keras.utils.normalize(x_test, axis = 1)

cargado = num_model.cargar_modelo(full_path)
user_predictions = cargado.predict([x_test])

num_model.predecir_entrada(cargado, x_test, user_predictions)