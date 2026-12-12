# region Домашка: ******************************************************************



# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# № 66 Джобс 31.08.2020(Уровень: Базовый)
# Текстовый файл состоит не более чем из 106 латинских символов К, О, Т.
# Определите максимальное количество подряд идущих комбинаций КОТ.

# Вариант 1 - ctrl + F
'''
s = open('files/24.txt').readline()
print(s)

print(len('KOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOTKOT') / 3)
'''
from turtledemo.round_dance import stop

# № 2419 (Уровень: Базовый)
# В текстовом файле находится цепочка из символов латинского алфавита A, B, C
# длиной не более 106 символов.
# Найдите длину самой длинной подцепочки, состоящей из символов C
'''
# Вариант 1

s = open('files/24.txt').readline()
print(s)
print(len('CCCCCCCCCCC'))  # 11

# Вариант 2

s = open('files/24.txt').readline()
s = s.replace('A', 'B').replace('B', ' ')
print(max([len(x) for x in s.split()]))

# Вариант 3

s = open('files/24.txt').readline()
cnt = 1
maxi = 0
for i in range(len(s)-1):
    if s[i:i+2] == 'CC':
        cnt += 1
    else:
        maxi = max(maxi, cnt)
        cnt = 1
print(maxi)

# Вариант 4

from re import *
s = open('files/24.txt').readline()
pat = '[C]+'
M = [x.group(0) for x in finditer(pat, s)]
print(M)
print(max([len(x) for x in M]))
'''

# № 1866 Основная волна 2021(Уровень: Базовый)
# Найдите максимальную длину подстроки, в которой символы a и d не стоят рядом.
'''
s = open('files/24.txt').readline()
while 'ad' in s or 'da' in s:
    s = s.replace('ad', 'a d').replace('da', 'd a')
print(max([len(x) for x in s
          .split()]))

s = open('files/24.txt').readline()
cnt = 1
maxi = 0
for i in range(len(s)-1):
    if s[i:i+2] == 'ad' or s[i:i+2] == 'da':
        maxi = max(maxi, cnt)
        cnt = 1
    else:
        cnt += 1

print(maxi)
'''


# № 2393 (Уровень: Базовый)
# Определите максимальное количество идущих подряд цифр, расположенных в неубывающем порядке.
'''
s = open('files/24.txt').readline()
cnt = 1
maxi = 0
for i in range(len(s)-1):
    if s[i] <= s[i+1]:
        cnt += 1
    else:
        maxi = max(maxi, cnt)
        cnt = 1
print(maxi)
'''


# № 2420 (Уровень: Базовый)
# В текстовом файле находится цепочка из символов латинского алфавита A, B, C, D, E, F.
# Найдите длину самой длинной подцепочки, состоящей из символов A, B, E, F (в произвольном порядке).
'''
s = open('files/24.txt').readline()
s = s.replace('D', 'C').replace('C', ' ')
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
print(max([len(x) for x in M]))
'''



# № 2250 (Уровень: Базовый)
# Текстовый файл содержит только заглавные буквы латинского алфавита(ABC…Z).
# Определите максимальное количество идущих подряд символов, среди которых не более одной буквы A.
'''
s = open('files/24.txt').readline()
s = s.split('A')
maxi = 0
for i in range(len(s)-1):
    r = 'A'.join(s[i:i+2])
    maxi = max(maxi, len(r))
print(maxi)

from re import *
s = open('files/24.txt').readline()
pat = '[B-Z]+[A][B-Z]+'
M = [x.group(0) for x in finditer(pat, s)]
print(max([len(x) for x in M]))
'''


# № 2251 (Уровень: Базовый)
# Текстовый файл содержит только заглавные буквы латинского алфавита(ABC…Z).
# Определите максимальное количество идущих подряд символов, среди которых не более двух букв D.
'''
s = open('files/24.txt').readline()
s = s.split('D')
maxi = 0
for i in range(len(s)-2):
    print(s[i], s[i+1], s[i+2])
    r = 'D'.join(s[i:i+3])
    maxi = max(maxi, len(r))
print(maxi)
'''



# № 9753 Основная волна 19.06.23(Уровень: Сложный)
# Текстовый файл состоит из символов T, U, V, W, X, Y и Z.
# Определите в прилагаемом файле максимальное количество идущих подряд символов,
# среди которых символ Y встречается не более 150 раз.

# максимальное количество идущих подряд символов,
# среди которых символ Y встречается не более 3 раз.'
'''
s = open('files/24.txt').readline()
s = s.split('Y')
maxi = 0
for i in range(len(s)-150):
    r = 'Y'.join(s[i:i+151])
    maxi = max(maxi, len(r))
print(maxi)
'''

'''
s = 'xxxxYxxYxxxxxxYxxxxYxxxxxxxxxxxYxxxYxxxxxxxYxxxxx'
# xxxxYxxYxxxxxxYxxxx
# xxYxxxxxxYxxxxYxxxxxxxxxxx
# xxxxxxYxxxxYxxxxxxxxxxxYxxx
# xxxxYxxxxxxxxxxxYxxxYxxxxxxx
# xxxxxxxxxxxYxxxYxxxxxxxYxxxxx
s = s.split('Y')
maxi = 0
for i in range(len(s)-3):
    r = 'Y'.join(s[i:i+4])
    print(len(r), r)
    maxi = max(maxi, len(r))
print(maxi)
'''



# № 19887 (Уровень: Базовый)
# (М. Попков) Во входном файле в строчку записаны арабские цифры от 0 до 9 включительно.
# Требуется найти самую длинную последовательность, в которой чётные и нечётные цифры чередуются.


from re import *
s = open('files/24.txt').readline()
pat = '([02468][13579])+|([13579][02468])+'
M = [x.group(0) for x in finditer(pat, s)]
print(M)
print(max([len(x) for x in M]))

s = open('files/24.txt').readline()
for x in '02468':
    s = s.replace(x, '*')
for x in '13579':
    s = s.replace(x, '+')
while '++' in s or '**' in s:
    s = s.replace('++', '+ +').replace('**', '* *')
print(max([len(x) for x in s.split()]))

# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [1, 2, 8, 9, 10, 15, 16, 17, 19-21, 23, 24.1, 25]
# КЕГЭ = []
# todo на следующем уроке: 24
