"""
Entrada: Un numero
Proces: Checar el residuo del numero entre 2 y comparar
Salida: Si es par o impar el numero"""
def es_par (numero):
    if numero%2==0:
        return True
    else:
        return False
    
def main():
    numero=int(input("Ingrese un numero entero: "))
    if es_par(numero):
        print("Numero es par")
    else:
        print("Numero es impar")

main()