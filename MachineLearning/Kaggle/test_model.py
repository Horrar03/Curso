import cv2, os, random
import tensorflow as tf

CATEGORIES  = ['Cat', 'Dog'] #Lista con los posibles animales, valor 0 para Gato, valor 1 para Perro

imagenes = int(input("¿Cuantoas veces quieres que el modelo intente adivinar que animal es? "))

def seleccionar_animal(): 
    try:    
        seleccion = random.choice(CATEGORIES) #Selecciona una categoria de manera aleatoria
        animales = os.listdir(f'C:/Users/luis.serna.109/Documents/Practicas/datasets/PetImages/{seleccion}') #Asigna el directorio del animal seleccionado
        animal_seleccionado = random.choice(animales) #Selecciona una foto aleatoria del directorio del animal
        filepath = f'C:/Users/luis.serna.109/Documents/Practicas/datasets/PetImages/{seleccion}/{animal_seleccionado}' #Obtiene el directorio donde esta almacenado el animal
        #print(f"Se selecciono un: {seleccion}")
        #print(animales)
        #print(f"Se selecciono: {animal_seleccionado}")

    except Exception as e:
        print(e)
        pass

    return filepath

PATH = os.path.join('MachineLearning', 'Kaggle')
MODEL_NAME = 'CatsNDogs.keras'
fullpath = os.path.join(PATH, MODEL_NAME)

def preparar(filepath): #Almacena ruta de la imagen, la procesa y normaliza para su prediccion
    IMG_SIZE = 50
    img_array = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
    new_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
    return (new_array.reshape(-1, IMG_SIZE, IMG_SIZE, 1) / 255)

model = tf.keras.models.load_model(fullpath) #Carga el modelo previamente entrenado
i = 0
running = True

while running:
    if i != imagenes:
        try:

            image_path = seleccionar_animal() #Llama la funcion de la imagen y guarda el directorio en una variable local
            prediction = model.predict([preparar(image_path)]) #Intenta predecir que animal
            imagen = cv2.imread(image_path, cv2.IMREAD_COLOR) #Creamos una variable con la imagen que se selecciono de manera aleatoria
            window_name = 'image' #Asigna un nombre a la ventana que se abrira con la imagen
            #print("Its a:", CATEGORIES[int(prediction[0][0])])

            probabilidad = tf.round(prediction)[0][0] #Redondea la probabilidad que sea un gato o un perro
            # prediction es un tensor (1, 1) que contiene la probabilidad de la Clase 1 (Dog). 
            # tf.round() convierte esta probabilidad a 0 o 1 (aplicando umbral de 0.5).
            
            print("It's a: ", CATEGORIES[int(probabilidad)]) #Dependiendo que valor es el que se acerque mas a 1 se selecciona una de las categorias
            cv2.imshow(window_name, imagen) #Muestra la imagen del animal
            cv2.waitKey(0) #Espera que se cierre la ventana para continuar
            #print(image_path) #Imprime en consola la ruta de la imagen
            i += 1 #Suma un valor a i y pasa a la siguiente

        except Exception as e:
            print(e)
            pass
    else:
        print("La sesion ha finalizado")
        running = False