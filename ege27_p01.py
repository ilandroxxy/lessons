# region Домашка: ******************************************************************

# № 7347 (Уровень: Базовый)
# 📎 Поделиться ссылкой на задачу: https://stepik.org/lesson/1228672/step/10?unit=1242205
'''
def f(x, end):
    if x > end:
        return 0
    if x == end:
        return 1
    summa = 0
    summa += f(x + 1, end)
    summa += f(x * 2, end)
    summa += f(x * 2 + 1, end)
    summa += f(x*10, end)
    return summa

print(f(1, 14))


def f(x, end):
    if x > end:
        return 0
    if x == end:
        return 1
    h = [f(x + 1, end), f(x * 2, end), f(x * 2 + 1, end), f(x*10, end)]
    return sum(h)

print(f(1, 14))


def f(x, end):
    if x > end:
        return 0
    if x == end:
        return 1
    return f(x + 1, end) + f(x * 2, end) + f(x * 2 + 1, end) + f(x*10, end)

print(f(1, 14))
'''



# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# № 4621 Основная волна 2022(Уровень: Базовый)
'''
def F(n):
    if n < 3:
        return 2
    if n > 2 and n % 2 == 0:
        return 2 * F(n - 2) - F(n - 1) + 2
    if n > 2 and n % 2 != 0:
        return 2 * F(n - 1) - F(n - 2) - 2

print(F(17))
'''


# № 4704 Демоверсия 2023(Уровень: Базовый)
'''
import sys
sys.setrecursionlimit(10**8)

def F(n):
    if n == 1:
        return 1
    if n > 1:
        return n * F(n - 1)

print(F(2023) // F(2020))
'''


# № 17557 Основная волна 08.06.24(Уровень: Базовый)
'''
import sys
sys.setrecursionlimit(10**8)

def F(n):
    if n == 1:
        return 1
    if n > 1:
        return 2 * n * F(n - 1)

print( (F(2024) // 16 - F(2023)) // F(2022) )
'''
#     print( (F(2024) / 16 - F(2023)) / F(2022) )
#             ~~~~~~~~^~~~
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


# № 23275 Основная волна 11.06.25(Уровень: Базовый)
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
from fractions import *
from functools import *

@lru_cache(None)
def F(n):
    if n < 2:
        return 1
    if n > 1 and n % 2 == 0:
        return Fraction(n, 3) * F(n - 1)
    if n > 1 and n % 2 != 0:
        return 6 * F(n - 1)

for n in range(2050):
    F(n)

print(F(2027) // F(2025))
'''


# № 25355 ЕГКР 13.12.25(Уровень: Базовый)
# Алгоритм вычисления функций
# F(n) и G(n), где n - целое число, задан следующими соотношениями:
# F(n)=F(n−4)+3580, если n≥19;
# F(n)=6×(G(n−7)−36), если n<19;

# G(n)=n/20+28, если n≥248045;
# G(n)=G(n+9)−4, если n<248045.
# Чему равно значение функции F(673)?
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
    if n >= 248045:
        return n / 20 + 28
    if n < 248045:
        return G(n + 9) - 4

for n in range(250_000-1, -1, -1):
    G(n)

for n in range(700):
    F(n)

print(F(673))
'''


#
# № 27076 (Уровень: Средний)

from functools import *

@lru_cache(None)
def F(n):
    if n < 43:
        return G(n + 4)
    if n >= 43:
        return 2 * F(n - 2) - F(n - 4) + 2


@lru_cache(None)
def G(n):
    if n < 11240:
        return G(n + 3) + 2
    if n >= 11240:
        return Q(n)

@lru_cache(None)
def Q(n):
    if n < 21:
        return n + 4
    if n >= 21:
        return Q(n - 4) + 2

for n in range(11500):
    Q(n)

for n in range(11500-1, -1, -1):
    G(n)

for n in range(2100):
    F(n)

print(F(2026))


# № 25397 (Уровень: Средний)

# № 25398 (Уровень: Средний)

# № 25399 (Уровень: Средний)

# № 25400 (Уровень: Средний)

#
# № 28937 ЕГКР 18.04.26(Уровень: Базовый)




# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [16, 22, 23, 24, 25]
# КЕГЭ = []
# todo на следующем уроке: 27
