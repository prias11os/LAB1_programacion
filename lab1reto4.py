from lab1reto3 import fileExists
import sys
from json import dumps


# Para este reto deberá añadir al módulo de Python una función para permitir el inicio de sesión 
# de un usuario registrado. Esta función debe verificar que el usuario existe y que ha 
# proporcionado una contraseña correcta, en ese caso deberá incluirse un nuevo campo en el 
# diccionario para indicar que la sesión está activa. En el nuevo campo puede almacenar el valor 
# que desee, teniendo en cuenta que para la segunda entrega del proyecto en ese campo se 
# almacenará la dirección IP del usuario.


def userExist(id, usuarios,password):
    try:
        for usuario in usuarios:
            if usuario['id'] == id and usuario['password'] == password:
                usuario["session"] = "active"
                print(f"Bienvenido: {usuario['name']}")
                with open("usuarios.txt", "w") as file:
                    for usuario in usuarios:
                        file.write(dumps(usuario) + "\n") #lo convierte en una cadena JSON y lo escribe en el archivo
                    return True
                
        return False
    
    except Exception as e:
        print(f"Error al verificar el usuario: {e}")
        sys.exit(1)

#Voy a crear una funcion para que el usuario pueda iniciar sesión
def login(id, password):
    try:
        usuarios = fileExists() #Obtiene la lista de usuarios existentes
        
        if userExist(id, usuarios,password):
            print("Inicio de sesión exitoso.")
        else:
            print("ID o contraseña incorrectos. Inténtalo de nuevo.")

    except Exception as e:
        print(f"Error al iniciar sesión: {e}")
        print("ID o contraseña incorrectos. Inténtalo de nuevo.")
        sys.exit(1)