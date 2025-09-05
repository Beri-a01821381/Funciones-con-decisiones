"""
Entrada: Un año
Proceso: Division entre 4,100 y 400
Salida: True o false"""

def es_bisiesto(anio):
    if (anio%400)==0:
        return True
    elif (anio%100)==0:
        return False
    elif (anio%4)==0:
        return True

def main():
    anio=int(input("Ingrese un año: "))
    if es_bisiesto(anio):
        print ("True")
    else:
        print("False")

main()