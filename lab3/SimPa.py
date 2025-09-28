import fileinput
import sys
import re

lista = list()
fi = fileinput.input()

for red in sys.stdin:
    lista.append(red)

ulazni_nizovi = lista[0].strip()
skup_stanja = lista[1].strip()
skup_ulaznih_znakova = lista[2].strip()
skup_znakova_stoga = lista[3].strip()
skup_prihvatljivih_stanja = lista[4].strip()
pocetno_stanje = lista[5].strip()
pocetni_znak_stoga = lista[6].strip()
fja_prijelaza = lista[7:]

pomocna_varijabla_1 = pocetno_stanje
pomocna_varijabla_2 = pocetni_znak_stoga
prazna_vr = None
rjecnik = dict()
strelica_prijelaza = '->'

j = 0
while j < len(fja_prijelaza):
    pom_var_rj = fja_prijelaza[j].strip().split(strelica_prijelaza)
    rjecnik[pom_var_rj[0]] = pom_var_rj[1]
    j += 1

def kljucRjecnika(pocetno_stanje, ulaz, pocetni_znak_stoga):
    kljuc_rjecnika = pocetno_stanje
    kljuc_rjecnika += ','
    kljuc_rjecnika += ulaz
    kljuc_rjecnika += ','
    kljuc_rjecnika += pocetni_znak_stoga
    return kljuc_rjecnika

def kljucRjecnikaPom(pocetno_stanje, ulaz, pocetni_znak_stoga):
    kljuc_rjecnika = pocetno_stanje
    kljuc_rjecnika += ','
    kljuc_rjecnika += ulaz[0]
    kljuc_rjecnika += ','
    kljuc_rjecnika += pocetni_znak_stoga[0]
    return kljuc_rjecnika

def kljucRjecnikaDolar(pocetno_stanje, ulaz, dolar):
    kljuc_rjecnika = pocetno_stanje
    kljuc_rjecnika += ','
    kljuc_rjecnika += ulaz
    kljuc_rjecnika += ','
    kljuc_rjecnika += dolar
    return kljuc_rjecnika

n = 5
def prekid1():
    prekid2()

def prvo_rj(rjesenje):
    rjesenje.append('1')
    print('|'.join(rjesenje))

def drugo_rj(rjesenje):
    rjesenje.append('0')
    print('|'.join(rjesenje))

def trece_rj(neuspjeli_pokusaj, rjesenje):
    rjesenje.append(neuspjeli_pokusaj)
    print('|'.join(rjesenje))

def prazno_stanje_u_rjecniku(kljuc_rjecnika, dolar):
    prazno_stanje = kljuc_rjecnika.split(',')[0] + ',' + dolar + ',' + kljuc_rjecnika.split(',')[2]
    return prazno_stanje

def prekid2():
    return

for i in range(4, n):
    rjesenje = list()
    prazan_str = ''
    dolar = '$'
    povisilica = '#'
    neuspjeli_pokusaj = 'fail|0'

for i in range(len(ulazni_nizovi.split('|'))):
    ulaz = ulazni_nizovi.split('|')[i]
    ulaz = ulaz.replace(',', prazan_str)
    duljina_ulaza = len(ulaz)
    duljina_pocetnog_znaka_stoga = len(pocetni_znak_stoga)
    pocetno_stanje = pomocna_varijabla_1
    praznoStanje = 0
    prvi_ispis = 1

    while 1:
        if duljina_ulaza != 0:
            if duljina_ulaza < 0:
                exit('Error: Wrong input!')
            else:
                kljuc_rjecnika = kljucRjecnika(pocetno_stanje, ulaz[0], pocetni_znak_stoga)
                klj_rj = kljuc_rjecnika.split(',')

                if prvi_ispis:
                    pocetni_znak_stoga = pomocna_varijabla_2
                    rjesenje.append(pocetno_stanje + povisilica + pocetni_znak_stoga)
                    kljuc_rjecnika = kljucRjecnika(pocetno_stanje, ulaz[0], pocetni_znak_stoga)
                    prvi_ispis = 0

                if len(pocetni_znak_stoga) > 1:
                    kljuc_rjecnika = kljucRjecnikaPom(pocetno_stanje, ulaz[0], pocetni_znak_stoga[0])

                elif pocetni_znak_stoga == prazan_str:
                    kljuc_rjecnika = kljucRjecnikaDolar(pocetno_stanje, ulaz[0], dolar)

                prazno_stanje = prazno_stanje_u_rjecniku(kljuc_rjecnika, dolar)

                if kljuc_rjecnika in rjecnik or prazno_stanje in rjecnik:
                    if ulaz == dolar:
                       if pocetno_stanje in skup_prihvatljivih_stanja:
                          prvo_rj(rjesenje)
                          prekid1()
                          break

                    pom = 0
                    while pom < 1:
                        vrijednost_rjecnika = rjecnik.get(kljuc_rjecnika)
                        pom += 1

                    pom = 0
                    if rjecnik.get(kljuc_rjecnika) != prazna_vr:
                        pom += 1
                    else:
                        vrijednost_rjecnika = rjecnik.get(kljuc_rjecnika.split(',')[0] + ',' + dolar + ',' + kljuc_rjecnika.split(',')[2])
                        praznoStanje = 1

                    for i in range(1):
                        pocetno_stanje = vrijednost_rjecnika.split(',')[0]
                        pocetni_znak_stoga = vrijednost_rjecnika.split(',')[1] + pocetni_znak_stoga[1:]

                    if pocetni_znak_stoga[0] != dolar:
                        broj = 154
                        zbroj = 0
                        while broj > 0:
                            znam = broj % 10
                            broj = broj // 10
                            zbroj += znam
                    else:
                        pocetni_znak_stoga = pocetni_znak_stoga.replace(dolar, prazan_str)

                    if pocetni_znak_stoga != prazan_str:
                        for x in pocetni_znak_stoga:
                            pom += 1
                    else:
                        pocetni_znak_stoga = dolar

                    if praznoStanje:
                        pom = 1
                        praznoStanje = 0
                    else:
                        ulaz = ulaz[1:]
                        praznoStanje = 0

                    if ulaz == prazan_str:
                        ulaz = dolar

                    rjesenje.append(pocetno_stanje + povisilica + pocetni_znak_stoga)

                elif ulaz == dolar:
                    if pocetno_stanje not in skup_prihvatljivih_stanja:
                        drugo_rj(rjesenje)
                    else:
                        prvo_rj(rjesenje)
                    rjesenje = list()
                    prekid1()
                    break

                else:
                    trece_rj(neuspjeli_pokusaj, rjesenje)
                    rjesenje = list()
                    prekid1()
                    break
