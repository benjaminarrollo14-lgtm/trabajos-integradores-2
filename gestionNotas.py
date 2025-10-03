# Diccionario de alumnos

diccionarioAlumnos = {
    60902: "Rodolfo Fernandez",
    61654: "Luis Gomez",
    61852: "Andrea Pereira",
    61754: "Juan Cruz Gonzales",
}

# Lista de materias

materias = [
    ["Materia", "Nota N°1", "Nota N°2", "Promedio Notas"],
    ["Ciencias", "", "", ""],
    ["Historia", "", "", ""],
    ["Geografía", "", "", ""],
    ["Matemáticas", "", "", ""],
    ["Física", "", "", ""]
]

# Lista de notas finales
notasFinales = [
    ["Alumno", "Nota Final"],
    ["Rodolfo Fernandez", ""],
    ["Luis Gomez", ""],
    ["Andrea Pereira", ""],
    ["Juan Cruz Gonzales", ""]
]

# Variable auxiliar para las notas finales
posicionNotasFinales = 1

# Iteración para cada alumno
def notasAlumnos():
    global posicionNotasFinales
    for key in diccionarioAlumnos:
    
        print(f"\nAlumno {diccionarioAlumnos[key]}\n")
    
        for i in range(1, 6):
            print(f"Ingrese las notas para la materia {materias[i][0]} a continuacion:")
        
            # Pedir nota 1 con validacion
            while True:
                try:
                    nota1 = int(input("Ingrese la primer nota (1 a 10): "))
                    if 1 <= nota1 <= 10:
                        break
                    else:
                        print("La nota debe estar entre 1 y 10. Intente de nuevo.")
                except ValueError:
                    print("Entrada invalida. Porfavor, Ingrese un numero entero entre 1 y 10.")

            # Pedir nota 2 con validación
            while True:
                try:
                    nota2 = int(input("Ingrese la segunda nota (1 a 10): "))
                    if 1 <= nota2 <= 10:
                        break
                    else:
                        print("La nota debe estar entre 1 y 10. Intente de nuevo.")
                except ValueError:
                        print("Entrada inválida. Por favor, Ingrese un numero entero entre 1 y 10.")

            # Guardar notas en la tabla de materias
            materias[i][1] = nota1
            materias[i][2] = nota2
            materias[i][3] = (nota1 + nota2) / 2

        print(f"\nLas notas por cada materia del alumno {diccionarioAlumnos[key]} son:\n")
        for i in range(0, 6):
            print(f"{materias[i]}")
        mejorPromedioMaterias()
        posicionNotasFinales = promedioAlumno(posicionNotasFinales, diccionarioAlumnos[key])
    return

# Buscar mejor materia
def mejorPromedioMaterias():
    mejorMateria = materias[1][0]
    notaMejorMateria = materias[1][3]
    
    for i in range(1, 6):
        if materias[i][3] > notaMejorMateria:
            notaMejorMateria = materias[i][3]
            mejorMateria = materias[i][0]

    print(f"\nLa materia donde el alumno tuvo un mejor promedio fue: {mejorMateria}")
    return

# Calcular promedio general
def promedioAlumno(posicionNotasFinales, alumno):
    promedioGeneral = (materias[1][3] + materias[2][3] + materias[3][3] + materias[4][3] + materias[5][3]) / 5
    notasFinales[posicionNotasFinales][1] = promedioGeneral 
    
    print(f"\nEl promedio general del alumno {alumno} es: {promedioGeneral}")
    return posicionNotasFinales + 1

# Alumno con mejor promedio
def alumnoMejorPromedio(notasFinales):
    mejorPromedio = notasFinales[1][0]
    notaMejorPromedio = notasFinales[1][1]

    for i in range(2, 5):
        if notasFinales[i][1] > notaMejorPromedio:
            notaMejorPromedio = notasFinales[i][1]
            mejorPromedio = notasFinales[i][0]
    return mejorPromedio, notaMejorPromedio

notasAlumnos()

mejorPromedio, notaMejorPromedio = alumnoMejorPromedio(notasFinales)

print(f"\nEl alumno con el mejor promedio fue: {mejorPromedio} con {notaMejorPromedio}")
