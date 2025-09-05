"""
Entradas: Peso y altura
Proceso: peso/altura ** 2
Salida: Etiquetas: Bajo peso, normal, sobrepeso, obesidad"""

import math
def calcular_imc(peso, altura):
    imc = peso/math.pow(altura,2)
    return imc

def main():
    peso=float(input("Ingrese su peso en kg: "))
    altura=float(input("Ingrese su altura en mts: "))
    imc=calcular_imc(peso,altura)
    if imc<18.5:
        print("Bajo peso")
    elif imc<25:
        print("Peso normal")
    elif imc<30:
        print("Sobrepeso")
    else:
        print("Obesidad")
main()