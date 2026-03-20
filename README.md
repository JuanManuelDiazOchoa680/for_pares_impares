# for_pares_impares
Programa en python para digitar 20 números y que analize e imprima cuantos son impares y cuantos son impares

## Análisis

### Variables de entrada
- cant_pares=0
- cant_impares=0
- list_n="Números: "

### Procesamiento

for i in range(1, 21):

    n=int(input("Digite el valor No° "+str(i)+": "))
    list_n=list_n+str(n)+" "
    m=n%2
    if(m==0):
        cant_pares=cant_pares+1
    else:
        cant_impares=cant_impares+1


## Diseño

![diagrama de flujo](diagrama.png)

![alt text](image.png)

![alt text](image-1.png)

## Construcción

aparece en el archivo for_pares_impares.py la construcción del programa
