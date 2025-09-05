""" 
Entradas: Nota
Proceso: Posicionar la nota por los decimales
Salida: Nota equivalente"""
def calcula_grado(num):
    if num <= 0.9:
        print("Nota: A")
    elif num <= 0.8:
        print("Nota: B")
    elif num <= 0.7:
        print("Nota: C")
    elif num < 0.6:
        print("Nota: D")
    elif num <= 0.6:
        print("Nota: F")
    else:
        print("Score incorrecto")

def main():
    num=float(input("Ingrese su nota (0-1, con decimal): "))
    calf=calcula_grado(num)
main()