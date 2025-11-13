import cv2, os, random
import tensorflow as tf

CATEGORIES  = ['Cat', 'Dog']

imagenes = int(input("¿Cuantoas veces quieres que el modelo intente adivinar que animal es? "))

def seleccionar_animal():
    try:    
        seleccion = random.choice(CATEGORIES)
        print(f"Se selecciono un: {seleccion}")

        animales = os.listdir(f'C:/Users/luis.serna.109/Documents/Practicas/datasets/PetImages/{seleccion}')

        print(animales)

        animal_seleccionado = random.choice(animales)
        print(f"Se selecciono: {animal_seleccionado}")

        filepath = f'C:/Users/luis.serna.109/Documents/Practicas/datasets/PetImages/{seleccion}/{animal_seleccionado}'

    except Exception as e:
        print(e)
        pass

    return filepath

PATH = os.path.join('MachineLearning', 'Kaggle')
MODEL_NAME = 'CatsNDogs.keras'
fullpath = os.path.join(PATH, MODEL_NAME)

def preparar(filepath):
    IMG_SIZE = 50
    img_array = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
    new_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
    return (new_array.reshape(-1, IMG_SIZE, IMG_SIZE, 1) / 255)

model = tf.keras.models.load_model(fullpath)

i = 0
running = True

while running:
    if i != imagenes:
        try:
            seleccionar_animal()
            image_path = seleccionar_animal()
            prediction = model.predict([preparar(image_path)])
            imagen = cv2.imread(image_path, cv2.IMREAD_COLOR)
            window_name = 'image'
            #print("Its a:", CATEGORIES[int(prediction[0][0])])
            probabilidad = tf.round(prediction)[0][0]
            print("It's a: ", CATEGORIES[int(probabilidad)])
            cv2.imshow(window_name, imagen)
            print(image_path)
            cv2.waitKey(0)
            i += 1

        except Exception as e:
            print(e)
            pass
    else:
        print("La sesion ha finalizado")
        running = False