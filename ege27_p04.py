# region Домашка: ******************************************************************


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************



# № 6048 ФИПИ 04.02.23(Уровень: Базовый)
'''
def F(n):
    if n < 3:
        return 1
    if n > 2 and n % 2 == 0:
        return F(n - 1) + 2*n - 1
    if n > 2 and n % 2 != 0:
        return F(n - 2) + 2 * n

print(F(21) - F(19))
'''


# № 9785 Основная волна 20.06.23(Уровень: Базовый)
'''
import sys
sys.setrecursionlimit(10**8)

def F(n):
    if n < 7:
        return 7
    if n >= 7:
        return n + 1 + F(n - 2)

print(F(2024) - F(2020))
'''
#   [Previous line repeated 996 more times]
# RecursionError: maximum recursion depth exceeded



# 17557 Основная волна 08.06.24(Уровень: Базовый)
'''
import sys
sys.setrecursionlimit(10**8)

def F(n):
    if n == 1:
        return 1
    if n > 1:
        return 2 * n * F(n - 1)

print(  (F(2024) // 16 - F(2023)) // F(2022)  )
'''
#     print(  (F(2024) / 16 - F(2023)) / F(2022)  )
#              ~~~~~~~~^~~~
# OverflowError: integer division result too large for a float


# № 23275 Основная волна 11.06.25(Уровень: Базовый)
'''
import sys
sys.setrecursionlimit(10**8)

def F(n):
    return 2 * (G(n - 3) + 8)

def G(n):
    if n < 10:
        return 2 * n
    if n >= 10:
        return G(n - 2) + 1

print(F(15548))
'''

'''
from functools import *

def F(n):
    return 2 * (G(n - 3) + 8)

@lru_cache(None)
def G(n):
    if n < 10:
        return 2 * n
    if n >= 10:
        return G(n - 2) + 1

for n in range(16000):
    G(n)

print(F(15548))
'''

'''
return G(n - 2) + 1

for n in range(0, 1000, 1):
    G(n)
    
------------------

return G(n + 2) + 1

for n in range(1000-1, -1, -1):
    G(n)
'''



# № 18931 Новогодний вариант 2025(Уровень: Базовый)
'''
from functools import *

@lru_cache(None)
def F(n):
    if n <= 3:
        return n - 1
    if n > 3 and n % 2 == 0:
        return F(n - 2) + n / 2 - F(n - 4)
    if n > 3 and n % 2 != 0:
        return F(n - 1) * n + F(n - 2)

for n in range(5000):
    F(n)

print(F(4952) + 2 * F(4958) + F(4964))
'''


# № 25355 ЕГКР 13.12.25(Уровень: Базовый)
'''
from functools import *

@lru_cache(None)
def F(n):
    if n >= 19:
        return F(n - 4) + 3580
    if n < 19:
        return 6 * (G(n - 7) - 36)

@lru_cache(None)
def G(n):
    if n >= 248_045:
        return n / 20 + 28
    if n < 248_045:
        return G(n + 9) - 4


for n in range(250_000-1, -1, -1):
    G(n)

for n in range(700):
    F(n)

print(F(673))
'''


# № 25398 (Уровень: Средний)
# (Р. Косов) Алгоритм вычисления функций
# F(n) и G(n), где n - целое число, задан следующими соотношениями:
# F(n)=F(n−6)+2048, если n>30;
# F(n)=3×(G(n−5)+13), если n≤30;
# G(n)=2×n+50, если n≥221337;
# G(n)=G(n+11)−48, если n<221337.
# Чему равно значение функции F(5078)?
'''
from functools import *


@lru_cache(None)
def F(n):
    if n > 30:
        return F(n - 6) + 2048
    if n <= 30:
        return 3 * (G(n - 5) + 13)


@lru_cache(None)
def G(n):
    if n >= 221337:
        return 2 * n + 50
    if n < 221337:
        return G(n + 11) - 48


for n in range(230000 - 1, -1, -1):
    G(n)
for n in range(6000):
    F(n)

print(F(5078))
'''

# № 25397 (Уровень: Средний)
# (Р. Косов) Алгоритм вычисления функций F(n) и G(n), где n - целое число, задан следующими соотношениями:
# F(n)=F(n−4)+3020, если n>40;
# F(n)=3×(G(n−2)−15), если n≤40;
# G(n)=10×n+50, если n≥301208;
# G(n)=G(n+7)−21, если n<301208.
# Чему равно значение функции F(2026)?

'''
from functools import *

@lru_cache(None)
def F(n):
    if n > 40:
        return F(n - 4) + 3020
    if n <= 40:
        return 3 * (G(n - 2) - 15)


@lru_cache(None)
def G(n):
    if n >= 301208:
        return 10 * n + 50
    if n < 301208:
        return G(n + 7) - 21


for n in range(301208 - 1, -1, -1):
    G(n)

for n in range(2500):
    F(n)

print(F(2026))
'''

# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [16, 18, 23]
# КЕГЭ = []
# todo на следующем уроке:
