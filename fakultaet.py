# -*- coding: utf-8 -*-
"""
Created on Wed Nov 25 13:16:34 2026

Beispiel einer einfachen rekursiven Funktion: 
Die Fakultaet n! berechnet sich als n*fakutltat(n-1)

@author: Barbara Staehle, HTWG Konstanz
bstaehle@htwg-konstanz.de
"""

def fakultaet(n):
    """Berechne n! rekursiv."""
    if n < 1:
        return 1
    return n * fakultaet(n - 1)


# Demo
for i in range(26):
    print(f"{i}! = {fakultaet(i)}")