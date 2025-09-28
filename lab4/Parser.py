import fileinput
import sys
import re

fi = fileinput.input()
lista = list()

pom = 0
for line in sys.stdin:
    lista.insert(pom, line)
    pom += 1

for i in range(5):
    if i == 0:
        continue
    elif i == 1:
        pocetni_nezavrsni_znak = lista[0].strip()
    else:
        break

S = list()
S = pocetni_nezavrsni_znak
duljina_pnz = len(S) 

def pozitivan_ispis():
    print("\nDA")

def negativan_ispis():
    print("\nNE")

def prvo_a_pa_b():
    znak_A()
    znak_B()

def prvo_b_pa_a():
    znak_B()
    znak_A()

def prekid1():
    prekid2()

def prekid2():
    prekid3()

def prekid3():
    exit()

def else_fja():
    negativan_ispis()
    prekid1()

pozicija = 0
n = 5

for i in range(4, n):
    rjesenje = list()
    prazan_str = ''
    dolar = '$'
    povisilica = '#'
    neuspjeli_pokusaj = 'fail|0'

znak_S = 'S'
znak_a = 'a'
znak_b = 'b'
znak_c = 'c'

def pocetak():
    global pozicija
    print(znak_S, end = '')

    pom_za_pocetak = 0
    pom_za_pocetak += 15
    for i in range(pom_za_pocetak, pom_za_pocetak + 1):
        if pozicija <= abs(1 - duljina_pnz):
            if S[pozicija] == znak_a:
                pozicija += 1
                prvo_a_pa_b()
            elif S[pozicija] == znak_b:
                pozicija += 1
                prvo_b_pa_a()
            else:
                else_fja()
        else:
            else_fja()

def znak_A():
    global pozicija
    pom_za_A = 1
    print("A", end = '')
    while pom_za_A < 2:
        if pozicija <= abs(1 - duljina_pnz):
            if S[pozicija] == znak_b:
                pozicija += 1
                znak_C()
            elif S[pozicija] == znak_a:
                pozicija += 1
            else:
                else_fja()
        else:
            else_fja()
        pom_za_A += 1

def check_if_c(var, i, pom_znak):
    if (var == pom_znak):
        i += 2

def znak_B():
    global pozicija
    print("B", end = '')
    pom_za_B = 2
    while pom_za_B < 3:
        if pozicija < abs(1 - duljina_pnz):
            if S[pozicija] == znak_c:
                if S[pozicija + 1] == znak_c:
                    pozicija += 2
                    pocetak()
        if pozicija < abs(1 - duljina_pnz):
            if S[pozicija] == znak_b:
                if S[pozicija + 1] == znak_c:
                    pozicija += 2
        pom_za_B += 1

def znak_C():
    print("C", end = '')
    pom_za_c = 3
    while pom_za_c < 4:
        for i in range(2):
            znak_A()
        pom_za_c += 1

pocetak()

j = 7
granica = 9
while j < granica:
    if pozicija == duljina_pnz:
        pozitivan_ispis()
    else:
        negativan_ispis()
    j += 1
    granica -= 1
