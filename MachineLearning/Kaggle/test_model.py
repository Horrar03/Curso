import cv2, os, random
import tensorflow as tf

CATEGORIES  = ['Dog', 'Cat']

seleccion = random.choice(CATEGORIES)
print(f"Se selecciono un: {seleccion}")
animal_seleccionado = os.listdir('C:/Users/luis.serna.109/Documents/Practicas/datasets/PetImages/')

"""
PATH = os.path.join('MachineLearning', 'Kaggle')
MODEL_NAME = 'CatsNDogs.keras'
fullpath = os.path.join(PATH, MODEL_NAME)

def preparar(filepath):
    IMG_SIZE = 50
    img_array = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
    new_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
    return (new_array.reshape(-1, IMG_SIZE, IMG_SIZE, 1) / 255)

model = tf.keras.models.load_model(fullpath)

prediction = model.predict([preparar('C:/Users/luis.serna.109/Documents/Practicas/datasets/PetImages/Dog/17.jpg')])

imagen = cv2.imread('C:/Users/luis.serna.109/Documents/Practicas/datasets/PetImages/Dog/17.jpg', cv2.IMREAD_COLOR)
window_name = 'image'
print("Its a:", CATEGORIES[int(prediction[0][0])])
cv2.imshow(window_name, imagen)
cv2.waitKey(0)

"""