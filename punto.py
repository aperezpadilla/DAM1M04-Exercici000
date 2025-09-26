import time
# En un organisme tenim bacteris B1, B2 i cèl·lules CA
# Pasan los siguientes sucesos en este orden:
# cada 1 segundo:
#   * las celulas CA, se duplican
# Cada 2 segundos:
#   * cada bacteria B1 se come 3 celulas CA y se dublica, en caso de no
#     tener suficientes celulas para comer, se mueren.
# cada 3 segundos:
#   * cada 2 bacterias B2 matan 1 bacteria B1
#   * cada bacteria B1 se come 2 celulas CA y se duplican, en caso de no
#     tener suficientes celulas para comer, se mueren.
# cada 4 segundos:
#   * cada 5 celulas CA matan una Bacteria B1
#   * cada  3 Bacterias B1 matan una B2

comptador_segons = 1
b1 = 100
b2 = 50
ca = 100
while (b1 > 0 and b2 > 0) or (b1 > 0 and ca > 0) or (b2 > 0 and ca > 0):

    #Cada segon
    ca *= 2

    #Cada 2 segons
    if comptador_segons % 2 == 0:
        if ca >= b1 * 3:
            ca -= b1 * 3
            b1 *= 2
        else:
            b1 = ca // 3
            ca -= b1 * 3
            b1 *= 2

    #Cada 3 segons
    if comptador_segons % 3 == 0:
        if b1 > 0 and b2 // 2 < b1:
            b1 -= b2 // 2
            if b1 > 0:
                if ca > b1 * 2:
                    ca -= b1 * 2
                    b1 *= 2
                else:
                    b1 = ca // 2
                    ca -= b1 * 2
                    b1 *= 2
        else:
            b1 = 0

    #Cada 4 segons
    if comptador_segons % 4 == 0:
        if ca // 5 < b1 > 0:
            b1 -= ca // 5
        else:
            b1 = 0
        if b1 //3 < b2 > 0:
            b2 -= b1 // 3
        else:
            b2 = 0


    print(f"Segundo: {comptador_segons}")
    print(f"CA: {ca}, B1: {b1}, B2: {b2}")
    time.sleep(1)
    comptador_segons += 1