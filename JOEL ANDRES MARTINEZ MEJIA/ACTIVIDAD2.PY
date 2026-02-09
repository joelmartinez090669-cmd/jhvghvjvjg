nombres= []
edades= []
calificaciones= []

while True:
    nombre= input("Ingrese el nombre del estudiante:")
    edad= int(input("Ingrese la edad del estudiante: "))
    calificacion= float(input("Ingrese la calificacion del estudiante: "))

    nombres.append(nombre)
    edades.append(edad)
    calificaciones.append(calificacion)

    respuesta= input("¿Desea agregar a otro estudiante? (s/n): ").lower()
    if respuesta != 's':
        break

estudiantes= []
for i in range(len(nombres)):
    estudiantes.append([nombres[i], calificaciones[i]])
print(estudiantes)

