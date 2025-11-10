import tensorflow as tf
import matplotlib.pyplot as plt

mnist = tf.keras.datasets.mnist # mnist es una base de datos de numeros escritos a mano 28 x 28, del numero 0 al numero 9

(x_train, y_train), (x_text, y_text) = mnist.load_data()

x_train = tf.keras.utils.normalize(x_train, axis = 1)
x_test = tf.keras.utils.normalize(x_train, axis = 1)

model = tf.keras.models.Sequential()
model.add()

plt.imshow(x_train[0], cmap = plt.cm.binary)
plt.show()


