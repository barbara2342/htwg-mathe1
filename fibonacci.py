# -*- coding: utf-8 -*-
"""
Created on Wed Nov 25 13:22:06 2026

Beispiel einer einfachen rekursiven Folge: die Fibonacci-Zahlen
Erklärung: https://de.wikipedia.org/wiki/Fibonacci-Folge

Idee: die n. Fibonacci-Zahl berechnet sich als Summe ihrer beiden Vorgaenger

@author: Vibe & Barbara Staehle, HTWG Konstanz
bstaehle@htwg-konstanz.de
"""

def fib(n):
    """Berechne die n-te Fibonacci-Zahl rekursiv."""
    # Abfangen von Eingaben, die keine Zahlen sind bzw. negativ
    if not isinstance(n, int) or n < 0:
        raise ValueError("n muss eine nichtnegative ganze Zahl sein")
    if n <= 1:          # Basisfaelle: F(0) = 0, F(1) = 1
        return n
    return fib(n - 1) + fib(n - 2)   # Rekursion: F(n) = F(n-1) + F(n-2)


# Demo
for i in range(11):
    print(f"F({i}) = {fib(i)}")