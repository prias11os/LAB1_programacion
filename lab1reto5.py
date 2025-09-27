from lab1reto3 import fileExists
import sys
from json import dumps
# Para este reto incorporará elementos de los retos anteriores con el fin de crear un módulo de 
# Python para la gestión de consultas médicas. El módulo debe incluir al menos una función que 
# permita:
users = fileExists()

# verificar si el doctor existe y si su rol es 'doctor'
def doctorExist (idDoctor):
    try:
        for user in users:
            if user['id']==idDoctor and user['rol']=='doctor':
                return True
        return False     
    except Exception as e:
        print(f"Error: El medico con ID {idDoctor} no existe: {e}")
        sys.exit(1)

# verificar si el paciente existe y si su rol es 'paciente' y si su sesión está activa
def patientExist (idPatient):
    try: 
        for user in users:
            if user['id']==idPatient and user['rol']=='paciente' and user['session']=='active':
                return True
        return False
    except Exception as e:
        print(f"Error: El paciente con ID {idPatient} no existe: {e} o no está activo {user['session']}")
        sys.exit(1)
#funcion encargada de crear la cita, y de llamar a las funciones que verifican si el doctor y el paciente existen
def createDate (idDoctor, idPatient,fecha,hour):
    try:
        if doctorExist(idDoctor) and patientExist(idPatient):
            cita = {
                "idPatient":idPatient,
                "idDoctor":idDoctor,
                "date":fecha,
                "hour": hour
            }
            with open("citas.txt", "a") as file:
                file.write(dumps(cita) + "\n") #lo convierte en una cadena JSON y lo escribe en el archivo
                print("Cita registrada con éxito:")
                #Retornar el diccionario
                return cita
        else: 
            return("El doctor o el paciente no existen o el paciente no está activo")
    except Exception as e:
        return f"Error al registrar el usuario: {e}"

# Agendar consulta con un médico en una fecha y hora específica
def agendarConsultaMedica ():
    idDoctor, idPatient, fecha, hour = getData()#Es una tupla y llama a la función getData
    print (createDate(idDoctor,idPatient, fecha, hour)) #Imprime el resultado de la función createDate y llamaa a la función createDate

#Funcion hecha para pedir los datos al usuario
def getData ():
    idDoctor = input("Ingrese el ID del doctor: ")
    idPatient = input("Ingrese su ID: ")        
    fecha = input("Ingrese la fecha: ")
    hour = input("Ingrese la hora: ")
    return idDoctor, idPatient, fecha, hour