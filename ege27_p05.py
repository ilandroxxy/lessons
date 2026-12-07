# region Домашка: ******************************************************************


#  № 23747 Демоверсия 2026 (Уровень: Базовый)
# Откройте файл электронной таблицы, содержащей в каждой строке семь натуральных чисел.
# Определите сумму чисел в строке с наибольшим номером, для которой выполнены оба условия:
# – в строке есть одно число, которое повторяется трижды, остальные четыре числа различны;
# – среднее арифметическое неповторяющихся чисел строки не больше повторяющегося числа.
'''
n = 0
R = []
for s in open("files/9.csv"):
    M = sorted([int(x) for x in s.split(";")])
    n += 1
    copied3 = [x for x in M if M.count(x) == 3]  # M = [1, 2, 3, 4, 4, 4, 5] copied3 = [4, 4, 4]
    copied1 = [x for x in M if M.count(x) == 1]
    if len(copied1) == 4 and len(copied3) == 3:
        if sum(copied1) / len(copied1) <= copied3[0]:
            print(n, sum(M))
            R.append(sum(M))
print(R[-1])
'''


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************

# Номер 5
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

R = []
for n in range(1, 10000):
    n3 = convert(n, 3)
    if n % 5 == 0:
        n3 = n3 + n3[-2:]
    else:
        x = (n % 5) * 2
        n3 = n3 + convert(x, 3)
    r = int(n3, 3)
    if r <= 514:
        R.append(r)
print(max(R))
'''


# Номер 14
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

R = []
for x in range(2030):
    n = 5 ** 150 + 5 ** 100 - x
    n5 = convert(n, 5)
    if n5.count('0') == 52:
        R.append(x)
print(max(R))
'''


# Номер 15
'''
def F(x, a1, a2):
    M = 32 <= x <= 68
    N = 54 <= x <= 76
    A = a1 <= x <= a2
    return (not((M) or (N))) == (not A)

R = []
M = [x / 4 for x in range(20 * 4, 90 * 4)]
for a1 in M:
    for a2 in M:
        if all(F(x, a1, a2) for x in M):
            R.append(a2 - a1)
print(min(R))
'''


# Номер 23
'''
def F(a, b):
    if a > b:
        return 0
    elif a == b:
        return 1

    s = str(a)
    if s.count('1') >= 1:
        s = s.replace('1', '3')
        return F(a + 1, b) + F(int(s), b)
    else:
        return F(a + 1, b)


print(F(20, 76))
'''

# Номер 16
'''
import sys
sys.setrecursionlimit(10**8)

def F(n):
    if n < 100:
        return n ** 2
    if n > 99 and n % 2 == 0:
        return 1/2 * F(n - 1)
    if n > 99 and n % 2 != 0:
        return 2 * F(n - 1)

print(1000 * F(16384) / F(7777))
'''

# Номер 16
'''
from functools import *

@lru_cache(None)
def F(n):
    if n < 100:
        return n ** 2
    if n > 99 and n % 2 == 0:
        return 1/2 * F(n - 1)
    if n > 99 and n % 2 != 0:
        return 2 * F(n - 1)

for n in range(17000):
    F(n)

print(1000 * F(16384) / F(7777))
'''

# Номер 19-21
# 1 куча: s+2, s+3, s*3 | s >= 313 | 1 <= s <= 312
'''
def F(s, n):
    if s >= 313:
        return n % 2 == 0
    if n == 0:
        return 0
    h = [F(s+2, n-1), F(s+3, n-1), F(s*3, n-1)]
    return any(h) if (n - 1) % 2 == 0 else all(h)
    return any(h) if (n - 1) % 2 == 0 else any(h)

print(sum([s for s in range(1, 312+1) if F(s, n=2)]))
print([s for s in range(1, 312+1) if F(s, n=3) and not F(s, n=1)])
print(sum([s for s in range(1, 312+1) if F(s, n=4) and not F(s, n=2)]))
'''

# Номер 25
'''
def divisors(x):
    d = []
    for j in range(2, int(x ** 0.5) + 1):  # Не считая самого числа
        if x % j == 0:
            d += [j, x // j]
    return sorted(set(d))

cnt = 0
for x in range(750_000-1, -1, -1):
    d = [j for j in divisors(x) if len(divisors(j)) == 0 and j % 10 == 7]
    if len(d) > 0:
        F = sum(d) // len(d)
        if F != 0 and F % 111 == 0:
            print(x, F)
            cnt += 1
            if cnt == 5:
                break
'''


# Номер 8
'''
cnt = 0
from itertools import product
for p in product('01234567', repeat=5):
    num = ''.join(p)
    if num[0] != '0':
        if num[0] not in '1357':
            if num[-1] not in '46':
                if num.count('5') <= 2:
                    cnt += 1
print(cnt)
'''


# Номер 9

cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(';')]
    if max(M) < sum(M) - max(M):
        chet = [x for x in M if x % 2 == 0]
        nechet = [x for x in M if x % 2 != 0]
        if sum(chet) == sum(nechet):
            cnt += 1
print(cnt)


# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [5, 8, 9, 13, 14, 15, 16, 19-21, 23, 25]
# КЕГЭ = []
# todo на следующем уроке: 17, 24
# Полина и Вика
