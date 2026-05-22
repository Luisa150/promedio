def calcularpromediodeedad():
    cantidad_salones=int(input("digite la cantidad de salones "))
    suma_edades=0
    for j in range(1,cantidad_salones+1 ):
        cantidad_Alumnos=int(input("digite la cantida de alumnos "))
        for i in range(1,cantidad_Alumnos+1):
            Edad=float(input("digite la edad del alumno "))
            suma_edades=suma_edades+Edad

    promedio_edad=suma_edades/cantidad_Alumnos
    print(promedio_edad)

calcularpromediodeedad()