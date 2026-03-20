# Programa en Python para digitar 20 números y que analize e imprima cuantos son impares y cuantos son impares

# libraries
import math

# input and processing

cant_pares=0
cant_impares=0
list_n="Números: "

for i in range(1, 21):
    n=int(input("Digite el valor No° "+str(i)+": "))
    list_n=list_n+str(n)+" "
    m=n%2
    if(m==0):
        cant_pares=cant_pares+1
    else:
        cant_impares=cant_impares+1

# output

print(" ")
print("cantidad de valores pares: " +str(cant_pares))
print(" ")
print("cantidad de valores impares: " +str(cant_impares))
print(" ")
print(list_n)
