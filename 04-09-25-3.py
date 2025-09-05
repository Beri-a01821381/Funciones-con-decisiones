"""
Entradas: 3 Numeros enteros
Proceso: determinar el mayor
Salida: El mayor
"""

def calcular_mayor(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
    
def main():
    a=int(input("Ingrese un nuero: "))
    b=int(input("Ingrese un nuero: "))
    c=int(input("Ingrese un nuero: "))
    mayor=calcular_mayor(a,b,c)
    print(f"El mayor es {mayor}")
main()
