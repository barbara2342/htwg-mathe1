# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26, Dec 3rd 2026
examples from the lecture slides / blackboard

@author: Barbara Staehle, HTWG Konstanz
bstaehle@htwg-konstanz.de

"""

# %% Summe von k = 1 bis 4 ueber k^2

result = 0

print(f'initialwert: {result}')

for k in range(1,5):
    result = result + k**2
    print(f'Schleifenvariable: {k}, Zwischenergebnis: {result}') 
    
print(f'Ergebnis: {result}')

# %% Summe von k = 0 bis 3 ueber 2^k

result = 0

print(f'initialwert: {result}')

for k in range(0,4):
    result = result + 2**k
    print(f'Schleifenvariable: {k}, Zwischenergebnis: {result}')
    
print(f'Ergebnis: {result}')

# %% # %% Summe von k = 0 bis 3 ueber (-1)^k*2^k
result = 0

print(f'initialwert: {result}')


for k in range(0,4):
    result = result + (((-1)**k) * (2**k))
    print(f'Schleifenvariable: {k}, Zwischenergebnis: {result}')
    
print(f'Ergebnis: {result}')

# %% Summe von a = 1 bis 3 Summe von b = 5 bis 7 ueber a*b
result = 0

print(f'initialwert: {result}')


for a in range(1,4):
    for b in range(5,8):
        result = result + a*b
        print(f'Schleifenvariable: b:{b}, Zwischenergebnis: {result}')
    print(f'Schleifenvariable: a:{a}, Zwischenergebnis: {result}')
    
    
print(f'Ergebnis: {result}')


# %% Produkt von k = 1 bis 4 über k^2 
result = 1

print(f'initialwert: {result}')


for k in range(1,5):
    result = result * (k**2)
    print(f'Schleifenvariable: {k}, Zwischenergebnis: {result}')
    
    
    
print(f'Ergebnis: {result}')
