#Calcular una nota aleatoria entre el 1 y el 10 inclusive, para luego mostrar un mensaje según el valor:
#6, 7, 8, 9 y 10  ---> Promoción directa, la nota es ...
#4 y 5                ---> Aprobado, la nota es ...
#1, 2 y 3            ---> Desaprobado, la nota
# es ...

nota = int(input("La nota del alumno es " ))

if nota > 11 :
    print ("La nota debe estar entre 1 y 10")
elif nota >= 6 :
    print ("Promocion directa")
elif nota >= 4:
    print ("Aprobado")
else :
    nota >= 1
    print ("Desaprobado")



#lee la primner linea de codigo, poner el 11 como if y el ultimo como else