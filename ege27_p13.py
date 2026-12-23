# region Домашка: ******************************************************************


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************

'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
print(alp[:2])  # ['0', '1']
print(alp[:8])  # ['0', '1', '2', '3', '4', '5', '6', '7']
print(alp[:16])  # ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F']


n = 100_000
print(bin(n)[2:])  # 11000011010100000
print(int('11000011010100000', 2))  # 100000

print(oct(n)[2:])  # 303240
print(int('303240', 8))  # 100000

print(hex(n)[2:])  # 186a0
print(int('186a0', 16))  # 100000

print(int('12332132', 5))

alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

print(convert(100_000, 16))  # 186A0
print(convert(100_000, 5))  #
'''



# № 29346 Открытый вариант 2026(Уровень: Базовый)
# Определите количество цифр с чётным числовым значением
# в 36-ричной записи числа, заданного выражением:

# 5⋅1296 2021−4⋅216 2022+3⋅36 2023−2⋅62024−2025.
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
print(alp[::2])  # ['0', '2', '4', '6', '8', 'A', 'C', 'E', 'G' ...
print(alp[::2])  # ['0', '2', '4', '6', '8', 'A', 'C', 'E', 'G' ...

def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

n = 5 * 1296 ** 2021 - 4*216 ** 2022 + 3 * 36 ** 2023 -2 * 6 ** 2024 - 2025
n36 = convert(n, 36)
print(len([x for x in n36 if x in alp[::2]]))
'''


# № 33398 ЕГКР 12.12.26(Уровень: Базовый)
'''
R = []
for n in range(1, 10000):
    n2 = bin(n)[2:]
    if n2.count('1') % 2 == 0:
        n2 = '11' + n2[2:] + '0'
    else:
        n2 = '10' + n2[2:] + '1'
    r = int(n2, 2)
    if r > 231:
        R.append(n)
print(min(R))
'''



# № 31502 Демоверсия 2027(Уровень: Базовый)
'''
R = []
for n in range(1, 10000):
    n2 = bin(n)[2:]
    if n % 2 == 0:
        n2 = '11' + n2 + '11'
    else:
        n2 = '1' + n2 + '00'
    r = int(n2, 2)
    if r > 95:
        R.append(r)
print(min(R))
'''



# № 27760 Апробация 04.03.26(Уровень: Базовый)
# На вход алгоритма подаётся натуральное число N.
# Алгоритм строит по нему новое число R следующим образом.
# 1. Строится двоичная запись числа N.
# 2. Далее эта запись обрабатывается по следующему правилу:
# a) если число чётное, то к двоичной записи числа слева дописывается 10;
# б) если число нечётное, то к двоичной записи числа слева дописывается 1
# и справа дописывается 01.
# Полученная таким образом запись является двоичной записью искомого числа R.
# 3. Результат переводится в десятичную систему и выводится на экран.
# Укажите минимальное число R, которое может быть результатом работы
# данного алгоритма, при условии, что N больше, чем 18.
# В ответе запишите это число в десятичной системе счисления.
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
    # n2 = bin(n)[2:]
    n2 = convert(n, 2)
    if n % 2 == 0:
        n2 = '10' + n2
    else:
        n2 = '1' + n2 + '01'
    r = int(n2, 2)
    if n > 18:
        R.append(r)
print(min(R))
'''




# № 24629 (Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

n = 14**1402 + 28**501 - 14**51 - 1400
n14 = convert(n, 14)
print(n14.count('C'))
'''


# № 22426 (Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

n = 15 * 343 ** 2031 + 7*49 ** 1142 - 3 * 7 ** 111 + 7 ** 222 - 16809
n7 = convert(n, 7)
chet = [x for x in n7 if x in alp[0::2]]
nechet = [x for x in n7 if x in alp[1::2]]
print(len(chet) - len(nechet))
'''
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

n = 3 * 17 ** 777 + 15 * 17 ** 250 - 6 * 17 ** 100 + 2
n17 = convert(n, 17)
chet = [x for x in n17 if x in alp[0::2]]
print(len(set(chet)))
'''

#
# № 21900 Открытый вариант 2025(Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

R = []
for x in range(1, 2300):
    n = 7 ** 350 + 7**150 - x
    n7 = convert(n, 7)
    if n7.count('0') == 200:
        R.append(x)
print(max(R))
'''


# № 33407 ЕГКР 12.12.26(Уровень: Базовый)
'''
R = []
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
for x in alp[:23]:
    A = int(f'14353{x}17', 23)
    B = int(f'137{x}21', 23)
    if (A + B) % 22 == 0:
        R.append((A + B) // 22)
print(min(R))
'''


R = []
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
for x in alp[:22]:
    A = int(f'27{x}98876', 22)
    B = int(f'26{x}51', 22)
    C = int(f'711{x}5', 22)
    if (A + B + C) % 21 == 0:
        R.append((A + B + C) // 21)
print(min(R))



# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [2, 13, 15, 16, 19-21, 23]
# КЕГЭ = []
# todo на следующем уроке: 5, 14
# Кирилл и Алексей
