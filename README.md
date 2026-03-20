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


# mutiplos_7_y_9
programa en Python que averigua e imprima cuantos multiplos de 7 y cuantos multiplos de 9 hay en os numeros comprendidos entre 1000 y 5000

## Análisis

### Variables de entrada
- n=1000
- cant_m_7=0
- cant_m_9=0

### Procesamiento
for i in range(1, 4001):

    m1=n%7
    m2=n%9
    if(m1==0):

        n=n+1
        cant_m_7=cant_m_7+1
        print(f"el número {n} es multiplo de 7")
    elif(m2==0):

        n=n+1
        cant_m_9=cant_m_9+1
        print(f"el número {n} es multiplo de 9")
    else:

        n=n+1


## Diseño

![diagrama de flujo](diagrama2.png)

![alt text](image.png)

![alt text](image-1.png)

## Construcción

aparece en el archivo multiplos_7_y_9.py la construcción del programa





