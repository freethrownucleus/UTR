import sys
import re

lista = list()
for red in sys.stdin:
    lista.append(red)

uz = lista[0].strip().split(',')  # ulazni znakovi
uo = lista[1].strip()  # ulazni okidači
ps = lista[2].strip().split(',')  # prihvatljiva stanja
pocs = lista[3].strip()  # početno stanje
s = lista[4:]  # stanja

rjecnik = dict()

def sredivanje(glavna_lista, lista2, rjecnik, rjecnik2, rjecnik3):
    for i in range(len(glavna_lista)):
        if glavna_lista[i] == list():
            continue
        else:
            lista2.append(glavna_lista[i][0])

    for stupac in glavna_lista:
        if stupac == list():
            continue
        else:
            prvoStanje = stupac[0]
            ostatak = stupac[1:]

            for stanja in ostatak:
                rjecnik2[stanja] = prvoStanje

    sredivanje2(rjecnik, rjecnik2, rjecnik3)

def sredivanje2(rjecnik, rjecnik2, rjecnik3):
    for kljuc in rjecnik:
        tau = kljuc.split(',')
        if tau[0] not in rjecnik2:
            vr = rjecnik.get(kljuc)
            if vr in rjecnik2:
                rjecnik3[kljuc] = rjecnik2.get(vr)
            else:
                rjecnik3[kljuc] = rjecnik.get(kljuc)

def ispitivanje(a, b):
    for stupac in glavna_lista:
        if a in stupac and b in stupac:
            return True
    return False

posjeceni = set()

def dubinska_pretraga(stanje):
    if stanje not in posjeceni:
        posjeceni.add(stanje)
        for ulazniZnak in uo.split(','):
            rj = rjecnik.get(stanje + ',' + ulazniZnak)
            dubinska_pretraga(rj)

def pom_ispis():
    print(','.join(lista2))
    print(uo)
    print(','.join(ps))
    print(pocs)

def konacni_ispis():
    for kljuc in rjecnik3:
        spl = kljuc.split(',')
        if spl[0] in posjeceni:
            v = rjecnik3.get(kljuc)
            print(kljuc + "->" + v)

for var in s:
    str = var.strip().split('->')
    rjecnik[str[0]] = str[1]
    zar = str[0].split(',')
    zar2 = str[1].split(',')

dubinska_pretraga(lista[3].strip())

glavna_lista = list()
pst = list()
dst = list()

for i in range(len(uz)):
    if uz[i] in ps:
        dst.append(uz[i])
    else:
        pst.append(uz[i])

glavna_lista.append(pst)
glavna_lista.append(dst)

while 1:
    zam = 0
    bs = 0
    for stupac in glavna_lista:
        bo = 0
        for var in stupac:
            i = 0
            pocetni = 1
            pom = list()
            for ch in range(0, len(stupac) - stupac.index(var) - bo - 1):
                j = stupac[stupac.index(var) + 1 + i - bo]
                i += 1
                for ulazniZnak in uo.split(','):
                    if var + ',' + ulazniZnak in rjecnik:
                        a = rjecnik.get(var + ',' + ulazniZnak)
                    else:
                        a = 0

                    if j + ',' + ulazniZnak in rjecnik:
                        b = rjecnik.get(j + ',' + ulazniZnak)
                    else:
                        b = 0

                    if a == b:
                        continue
                    else:
                        if ispitivanje(a, b) == 0:
                            zam = 1
                            if var < j:
                                pom.append(j)
                                if pocetni == 1:
                                    pocetni = 0
                                    glavna_lista.append(pom)

                                glavna_lista[bs].remove(j)
                                bo += 1
                                break

                            else:
                                pom.append(var)
                                if pocetni == 1:
                                    pocetni = 0
                                    glavna_lista.append(pom)

                                glavna_lista.remove(var)
                                glavna_lista[bs].remove(var)
                                bo += 1
                                break
        bs += 1

    if zam == 0:
        break

lista2 = list()
lista3 = list()
lista3 = lista2.copy()
for i in range(len(glavna_lista) - 1):
    for j in range(i + 1, len(glavna_lista)):
        if glavna_lista[i] > glavna_lista[j]:
            temp = glavna_lista[i]
            glavna_lista[i] = glavna_lista[j]
            glavna_lista[j] = temp

rjecnik2 = dict()
rjecnik3 = dict()

sredivanje(glavna_lista, lista2, rjecnik, rjecnik2, rjecnik3)

niz = 'stanje'
for i in range(len(niz)):
    if (i == 0):
        lista3 = list()
        for stanje in lista2.copy():
            if stanje in posjeceni:
                lista3.append(stanje)
        lista2 = lista3[:]

        for kljuc in rjecnik2:
            t = kljuc.split(',')
            if t[0] in ps:
                ps.remove(t[0])
        break

ps2 = list()
for stanje in ps.copy():
    if stanje in posjeceni:
        ps2.append(stanje)
ps = ps2[:]

if pocs in rjecnik2:
    pocs = rjecnik2.get(pocs)

pom_ispis()
konacni_ispis()