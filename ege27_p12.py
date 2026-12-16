# region Домашка: ******************************************************************



# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# № 29346 Открытый вариант 2026(Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

n = 5 * 1296**2021 - 4*216**2022 + 3 *36**2023 - 2*6**2024 - 2025
n36 = convert(n, 36)
print(len([x for x in n36 if int(x, 36) % 2 == 0]))
print(len([x for x in n36 if x in alp[0::2]]))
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

n = 14 ** 1402 + 28 ** 501 - 14**51 - 1400
n14 = convert(n, 14)
print(n14.count('C'))
'''

# № 25353 ЕГКР 13.12.25(Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

R = []
for x in range(1, 27_000):
    n = 3 * 27**9 + 2 * 27 ** 6 + 27 ** 3 - x
    n27 = convert(n, 27)
    if n27.count('0') == 6:
        R.append(x)
print(min(R))
'''


# № 24890 (Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

R = []
for x in range(1, 7290):
    n = 27**298 + 27**269 - x
    n27 = convert(n, 27)
    R.append(n27.count('0'))
print(max(R))
'''


# № 22067 (Уровень: Средний)
# (Д. Бахтиев) Значение выражения записали в системе счисления с основанием 17.
# Сколько различных чётных цифр содержится в этой записи?
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

n = 3 * 17**777 + 15 * 17 ** 250 - 6 * 17**100 + 2
n17 = convert(n, 17)
print(len(set([x for x in n17 if x in alp[0::2]])))
'''


# № 19484 (Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

n = 5 * 729 ** 2024 + 3*243**1413 - 7 * 81 ** 169 - 2 * 9 ** 107 +  3017
n27 = convert(n, 27)
print(sum([int(x, 27) for x in n27 if x in alp[0::2] and int(x, 27) <= 25]))
print(sum([int(x, 27) for x in n27 if x in alp[0::2] and x <= alp[25]]))
print(sum([int(x, 27) for x in n27 if x in alp[0::2] and x <= 'P']))
'''


# № 33407 ЕГКР 12.12.26(Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
for x in alp[:23]:
    A = int(f'14353{x}17', 23)
    B = int(f'137{x}21', 23)
    if (A + B) % 22 == 0:
        print((A + B) // 22)
'''


# № 31360 Пересдача 08.07.26(Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
for x in alp[:22]:
    A = int(f'27{x}98966', 22)
    B = int(f'26{x}33', 22)
    C = int(f'522{x}5', 22)
    if (A + B + C) % 21 == 0:
        print((A + B + C) // 21)
'''

# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [5, 13, 14, 15, 16, 19-21, 23, 25]
# КЕГЭ = []
# todo на следующем уроке:
# Есения и Еся
