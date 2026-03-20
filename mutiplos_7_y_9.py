n=1000
cant_m_7=0
cant_m_9=0


for i in range(1, 4001):
    m1=n%7
    m2=n%9
    if(m1==0):
        n=n+1
        cant_m_7=cant_m_7+1
        print(f"el número {n} es multiplo de 7")
    else:
        n=n+1
    if(m2==0):
        n=n+1
        cant_m_9=cant_m_9+1
        print(f"el número {n} es multiplo de 9")
    else:
        n=n+1
    if(n>5000):
        break


print("")
print("la cantidad de multiplos de 7 son: " +str(cant_m_7))
print("")
print("la cantidad de multiplos de 9 son: " +str(cant_m_9))
print("")



