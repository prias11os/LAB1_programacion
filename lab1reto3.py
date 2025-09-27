from json import dumps,loads
import sys

#Reto 3: Registro de multiples usuarios

# Modifique el módulo de Python del punto anterior para que se puedan registrar 
# múltiples usuarios en el archivo de texto. En el caso de que el usuario ya exista en el archivo de texto, 
# la función debe retornar una cadena indicando el error, en caso contrario deberá retornar una cadena indicando
# el registro exitoso.

#Voy a crear una función que me permita saber si el archivo existe
def fileExists():
    try:
        usuarios = []
        with open("usuarios.txt", "r") as file: #lee el archivo en modo lectura
            usuarios = [loads(line) for line in file if line.strip()] #Carga cada línea del archivo como un diccionario y lo añade a la lista   
        return usuarios    
    except Exception as e:
        print(f"Error al leer el archivo: {e}")
        sys.exit(1)
    
#Voy a crear una función que me permita verificar si el usuario ya existe
def userExists(id, usuarios):
    try:
        for usuario in usuarios:
            if usuario['id'] == id:
                return True
        return False
    except Exception as e:
        print(f"Error: El usuario con ID {id} ya existe: {e}")
        sys.exit(1)    

#Función para crear el usuario y almacenar la información en un archivo de texto
def createUser(name, id, password, rol):

    try:
        exist = fileExists()
        if userExists(id, exist): 
            return ("El usuario ya existe")
        else:
            # Crear el nuevo usuario
            user = {
                "name": name,
                "id": id,
                "password": password,
                "rol": rol,
                "session": "inactive"
            }
            # Escribir el nuevo usuario en el archivo
            with open("usuarios.txt", "a") as file:
                file.write(dumps(user) + "\n") #lo convierte en una cadena JSON y lo escribe en el archivo
                print("Usuario registrado con éxito:")
                #Retornar el diccionario
                return user
    except Exception as e:
        return f"Error al registrar el usuario: {e}"


# Esta funcíon se encarga de recibir los datos del usuario, llama a otra función y a su vez
# esta función tiene un ciclo para permitir registrar varios usuarios
def registerAnother():
    while True:
        name, id, password, rol = getLogData()
        print(createUser(name, id, password, rol))

        option = input("¿Desea registrar otro usuario? (s/n): ").lower()
        if option != 's':
            print("Registro finalizado.")
            break   
        
#recibe los datos del usuario
def getLogData():
    name = input("Ingrese su nombre y apellidos completos: ")
    id = input("Ingrese su número de identificación: ")        
    password = input("Cree una contraseña: ")
    rol = input("Ingrese su rol (paciente, médico): ")
    return name, id, password, rol
