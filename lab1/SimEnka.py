import fileinput
import re

def sva_moguca_stanja(n, rijeseni_epsiloni): 
    if rijeseni_epsiloni == False:
        rijeseni_epsiloni = list()
    var = prijelazi.get((n, '$'), list())
    rijeseni_epsiloni.append(n)
    sva_stanja = list()
    
    if var:
        for el in var:
            sva_stanja.append(el)
            
            if el in rijeseni_epsiloni:
                continue
            
            for s in sva_moguca_stanja(el, rijeseni_epsiloni):
                sva_stanja.append(s)
                
    else:
        return list()
    return sva_stanja

SimEnka = fileinput.input()
nizovi_simbola = list()
prijelazi = {}

for i in SimEnka.readline().split('|'):
    nizovi_simbola.append(i.strip().split(','))

ps = SimEnka.readline().split(',')
simboli = SimEnka.readline().split(',')
skup_mogucih_stanja = SimEnka.readline().split(',')
pocetno_stanje = SimEnka.readline().strip()

for i in SimEnka:
    lijeva_strana = ''
    desna_strana = ''
    red = i.split('->')
    red0 = red[0]
    red1 = red[1]
    
    for el in red0:
        lijeva_strana += el
        
    lijeva_strana = lijeva_strana.split(',')
    
    for el in red1:
        desna_strana += el
        
    desna_strana = desna_strana.rstrip()
    
    if not lijeva_strana[1] == '#':
        trenutno_stanje = lijeva_strana[0]
        ulazni_simbol = lijeva_strana[1]
        sljedece_stanje = desna_strana.split(',')
        prijelazi[(trenutno_stanje, ulazni_simbol)] = sljedece_stanje
        
    else:
        continue

for lista_simbola in nizovi_simbola:
    stanje = sva_moguca_stanja(pocetno_stanje, False)
    stanje.append(pocetno_stanje)
    rjesenje = [stanje]
    
    for s in lista_simbola: 
        _sljedeca_stanja_ = set()
        
        for trenutno in stanje: 
            epsiloni = list()
            sljedece_stanje = prijelazi.get((trenutno, s), list())
            
            for ns in sljedece_stanje: 
                temp = sva_moguca_stanja(ns, False)
                
                for el in temp:
                    epsiloni.append(el)
                    
            sljedeca_stanja = set(sljedece_stanje).union(set(epsiloni))
            _sljedeca_stanja_ = _sljedeca_stanja_.union(sljedeca_stanja)
            
            if "#" in _sljedeca_stanja_:
               _sljedeca_stanja_.remove("#")
               
        stanje = _sljedeca_stanja_ 
        rjesenje.append(_sljedeca_stanja_)
        
    print('|'.join(','.join(sorted(set(rj))) if rj else '#' for rj in rjesenje))
