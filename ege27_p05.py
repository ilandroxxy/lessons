# region Домашка: ******************************************************************



# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# № 2419 (Уровень: Базовый)
# В текстовом файле находится цепочка из символов латинского алфавита A, B, C
# Найдите длину самой длинной подцепочки, состоящей из символов C

# Вариант 0 - ctrl + F
'''
s = open('files/24.txt').readline()
print(s)
print(len('CCCCCCCCCCC'))
'''

# Вариант 1
'''
s = open('files/24.txt').readline()
s = s.replace('A', 'B').replace('B', ' ')
print(max([len(x) for x in s.split()]))
'''
# Вариант 2
'''
s = open('files/24.txt').readline()
cnt = 1
maxi = 0
for i in range(len(s)-1):
    # x, y = s[i], s[i+1]
    if s[i:i+2] == 'CC':
        cnt += 1
    else:
        maxi = max(maxi, cnt)
        cnt = 1
print(maxi)
'''

# Вариант 3
'''
from re import *
s = open('files/24.txt').readline()
pat = '[C]+'
M = [x.group(0) for x in finditer(pat, s)]
print(M)
print(max([len(x) for x in M]))
'''


# № 1975 Демоверсия 2022(Уровень: Базовый)
# Текстовый файл состоит из символов P, Q, R и S.
#
# Определите максимальное количество идущих подряд символов в прилагаемом файле,
# среди которых нет идущих подряд символов P.
'''
s = open('files/24.txt').readline()
while 'PP' in s:
    s = s.replace('PP', 'P P')
print(max([len(x) for x in s.split()]))
'''
# PPxxxxxPP
#   xxxxx
# P PxxxxxP P


# № 2420 (Уровень: Базовый)
# В текстовом файле находится цепочка из символов латинского алфавита A, B, C, D, E, F.
# Найдите длину самой длинной подцепочки, состоящей из символов A, B, E, F (в произвольном порядке).
'''
s = open('files/24.txt').readline()
s = s.replace('C', 'D').replace('D', ' ')
print(max([len(x) for x in s.split()]))
'''

#
# № 2425 (Уровень: Базовый)
# В текстовом файле находится цепочка из символов латинского алфавита A, B, C, D, E, F.
# Найдите максимальную длину цепочки вида DBACDBACDBAC....
# (состоящей из фрагментов DBAC, последний фрагмент может быть неполным).
'''
s = open('files/24.txt').readline()
s = s.replace('DBAC', '*')
s = s.replace('DBA', '+')
s = s.replace('DB', '-')
for x in 'ABCDEF':
    s = s.replace(x, ' ')
s = s.replace('*', "DBAC")
s = s.replace('+', "DBA")
s = s.replace('-', "DB")
print(s.split())
print(max([len(x) for x in s.split()]))
'''


# № 2426 (Уровень: Базовый)
# Текстовый файл состоит не более чем из 106 символов 1, 2, 3, A, B, C.
# Определите максимальное количество идущих подряд цифр.
'''
s = open('files/24.txt').readline()
for x in 'ABC':
    s = s.replace(x, ' ')
print(max([len(x) for x in s.split()]))


from re import *
s = open('files/24.txt').readline()
pat = '[123]+'
M = [x.group(0) for x in finditer(pat, s)]
print(M)
print(max([len(x) for x in M]))
'''

# № 2478 (Уровень: Базовый)
# Текстовый файл состоит не более чем из 106 символов и содержит только заглавные латинские буквы и десятичные цифры.
# Определите максимальное количество идущих подряд символов, среди которых нет трёх одинаковых подряд идущих символов.
'''
s = open('files/24.txt').readline()
alp = sorted('QWERTYUIOPASDFGHJKLZXCVBNM')
for x in alp:
    while x*3 in s:
        s = s.replace(x * 3, f'{x * 2} {x * 2}')
print(max([len(x) for x in s.split()]))
'''


# № 2942 Апробация 19.02.2022(Уровень: Базовый)
# Текстовый файл состоит из символов А, В и С.
# Определите максимальное количество идущих подряд пар символов АВ или АС в прилагаемом файле.
'''
s = open('files/24.txt').readline()
s = s.replace('AB', '**')
s = s.replace('AC', '++')
for x in 'ABC':
    s = s.replace(x, ' ')
print(max([len(x) for x in s.split()]))
'''


# № 4479 Джобс 15.06.2022(Уровень: Сложный)
# Текстовый файл состоит из символов A, B и C.
# Определите максимальную длину подпоследовательности, состоящей из сочетаний AB и CAC.
#
# Искомая подпоследовательность должна состоять только из пар AB, или только из троек CAC,
# или только из пар AB и троек CAC в произвольном порядке следования этих сочетаний.

s = open('files/24.txt').readline()
s = s.replace('AB', '*')
s = s.replace('CAC', '+')
for x in "ABC":
    s = s.replace(x, ' ')
s = s.replace('*', 'AB')
s = s.replace('+', 'CAC')
print(max([len(x) for x in s.split()]))



# Прототип номер 2

# № 2250 (Уровень: Базовый)

# № 2251 (Уровень: Базовый)





# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [5, 8, 9, 13, 14, 15, 16, 17, 19-21, 23, 25, 24.1]
# КЕГЭ = []
# todo на следующем уроке:
# Полина и Вика
