#Reto 1: Representación de información del usuario

#Para este reto se debe codificar un programa que permita representar la información
#de usuarios mediante diccionarios. Escriba un programa que le solicite al usuario
#su información de registro y que la almacene usando un diccionario.

#Entradas de datos del usuario
nombre= input("Ingrese su nombre y apellidos completos: ")
identificacion= input("Ingrese su número de identificación: ")
contraseña= input("Cree una contraseña: ")
rol = input("Ingrese su rol (paciente, médico): ")

#Manera de representarlo con diccionario los datos del usuario
infUsuario = {
    "nombre": nombre,
    "identificacion": identificacion,
    "contraseña": contraseña,
    "rol": rol
}
print(infUsuario)