from json import dumps
#Reto 2: Almacenamiento en archivo de texto de la información del usuario   

# Modifique el programa del punto anterior para que la información del diccionario sea escrita en un archivo de texto. 
# Para esto haga uso de la función dumps del módulo de Python json (from json import dumps). El programa debe contar 
# con al menos una función y no debe generar errores durante la creación del archivo mediante un uso apropiado de las 
# excepciones, la función o funciones deben ser añadidas a un nuevo módulo de Python.

# Función para crear el usuario (Recibe como argumento name, id, password y el rol) y 
# almacenar la información en un archivo de texto
def createUser(name, id, password, rol):

    try:
        #Abrir el archivo, en caso de que no exista lo crea
        file = open("lab1reto2.txt","a")

        #Crear el diccionario con la información del usuario
        user = {
            "name": name,
            "id": id,
            "password": password,
            "rol": rol
        }  

        #Convertir el diccionario a formato JSON
        file.write(dumps(user) + "\n") 

        #Cerrar el archivo
        file.close()
        
        #Retornar el diccionario
        return user
    
    except:
        print("Error al crear el archivo")
        return None 
