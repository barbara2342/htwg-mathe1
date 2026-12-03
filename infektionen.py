# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 11:24:34 2026

Beispiel einer einfachen rekursiven Funktion: 
die Anzahl infizierter Personen an Tag n ist gleich Anzahl 
infizierter Personen am Tag n-1 * q 
(jede infizierte Person steckt q Personen an)

@author: Barbara Staehle, HTWG Konstanz
bstaehle@htwg-konstanz.de

"""

def infektionen(n,q):
    """Berechne Anzahl der Infizierten rekursiv."""
    if n < 1:
        return 100
    return q * infektionen(n - 1,q)


# Demo
for q in (1.2, 1.5, 2):
    for i in range(21):    
        print(f"Infizierte an Tag {i} mit q={q}: {infektionen(i,q):.0f}")
    print("")