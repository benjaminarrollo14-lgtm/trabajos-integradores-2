#Diccionario de almunos

diccionarioAlumnos = {
    60902 : "Rodolfo Fernandez",
    61654 : "Luis Gomez",
    61852 : "Andrea Pereira",
    61754 : "Juan Cruz Gonzales",
    }

#Lista de materias

materias = [["Materia", "Nota N°1", "Nota N°2", "Promedio Notas"], ["Ciencias", "", "", ""], ["Historia", "", "", ""], ["Geografía", "", "", ""], ["Matemáticas", "", "", ""], ["Física", "", "", ""]]

#Lista de notas finales

notasFinales = [["Alumno", "Nota Final"], ["Rodolfo Fernandez", ""], ["Luis Gomez", ""], ["Andrea Pereira", ""], ["Juan Cruz Gonzales", ""]]

#Variable auxiliar para las notas finales

posicionNotasFinales = 1

#Iteración para cada alumno

for key in diccionarioAlumnos:
    
    print(f"\nAlumno {diccionarioAlumnos[key]}\n")
    
    for i in range(1, 6):
        print(f"Ingrese las notas para la materia {materias[i][0]} a continuación:")
        nota1 = int(input("Ingrese la primer nota: "))
        nota2 = int(input("Ingrese la segunda nota: "))
        if nota1 > 0 and nota1 < 11 and nota2 > 0 and nota2 < 11:
            materias[i][1] = nota1
            materias[i][2] = nota2
            materias[i][3] = (nota1 + nota2) / 2
        else:
            print("Los datos ingresados son incorrectos. Intente de nuevo más tarde")

    print(f"\nLas notas por cada materia del alumno {diccionarioAlumnos[key]} son:\n")

    for i in range(0, 6):
        print(f"{materias[i]}")

    mejorMateria = materias[1][0]
    notaMejorMateria = materias[1][3]
    
    for i in range(1, 6):
        if materias[i][3] > notaMejorMateria:
            notaMejorMateria = materias[i][3]
            mejorMateria = materias[i][0]

    print(f"\nLa materia donde el alumno tuvo un mejor promedio fue: {mejorMateria}")

    promedioGeneral = (materias[1][3] + materias[2][3] + materias[3][3] + materias[4][3] + materias[5][3]) / 5
    
    notasFinales[posicionNotasFinales][1] = promedioGeneral 

    posicionNotasFinales += 1 
    
    print(f"\nEl promedio general del alumno {diccionarioAlumnos[key]} es: {promedioGeneral}")
    
#Alumno con mejor promedio

mejorPromedio = diccionarioAlumnos[60902]
notaMejorPromedio = notasFinales[1][1]

for i in range(1, 5):
    if notasFinales[i][1] > notaMejorPromedio:
        notaMejorPromedio = notasFinales[i][1]
        mejorPromedio = diccionarioAlumnos[key]

print(f"\nEl alumno con el mejor promedio fue: {mejorPromedio}") 



