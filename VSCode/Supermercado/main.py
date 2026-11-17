#Integrantes: Ketlen Quispe, Luis Bustos 
#Curso: 3D 
#Fecha: 11-11-2026
#Asignatura: Programación y Bases de Datos

import funciones

with open("informe.txt", "w") as informe:
    informe.write(str(funciones.productoMasCaro("productos.csv")) + "\n")
    informe.write(str(funciones.valorTotalBodega("productos.csv")) + "\n")
    informe.write(str(funciones.productoConMasIngresos("items.csv", "productos.csv")) + "\n")
    informe.write(str(funciones.TotalVentasDelMes("10", "2010", "items.csv", "productos.csv", "ventas.csv")) + "\n")
#Escribe toda la información en un archivo de texto llamado informe.txt, llamando a las funciones del archivo funciones.py y pasando los archivos csv como parámetros.
