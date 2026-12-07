# region Домашка: ******************************************************************


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************



# № 6743 Апробация 10.03.23(Уровень: Базовый)
'''
n = 0
R = []
from itertools import product
for p in product(sorted('СОЙКА'), repeat=5):
    word = ''.join(p)
    n += 1
    if word.count('О') <= 1:
        if word.count('СС') == 0:
            R.append(n)
print(max(R))
'''


# № 5488 (Уровень: Базовый)
# Полина составляет коды из букв слова ПОЛИНА.
# Код должен состоять из 8 букв, любую букву можно
# использовать произвольное число раз или не использовать вовсе.
# Полина хочет, чтобы согласных в каждом коде было больше, чем гласных.
# Сколько кодов, удовлетворяющих этому условию, она сможет составить?
'''
cnt = 0
from itertools import product
for p in product('ПОЛИНА', repeat=8):
    word = ''.join(p)
    sogl = [x for x in word if x in 'ПЛН']
    glas = [x for x in word if x not in 'ПЛН']
    if len(sogl) > len(glas):
        cnt += 1
print(cnt)


cnt = 0
from itertools import product
for p in product('ПОЛИНА', repeat=8):
    word = ''.join(p)
    for x in 'ПЛН':
        word = word.replace(x, '*')
    for x in 'ОИА':
        word = word.replace(x, '+')
    if word.count('*') > word.count('+'):
        cnt += 1
print(cnt)
'''

# Третий прототип

# № 5430 Джобс 21.12.22(Уровень: Сложный)
# Сколько существует девятиразрядных десятичных чисел таких,
# в которых есть хотя бы 3 различные цифры?
'''
cnt = 0
from itertools import product
for p in product('0123456789', repeat=9):
    num = ''.join(p)
    if num[0] != '0':
        if len(set(num)) >= 3:
            cnt += 1
print(cnt)
'''


# № 6892 OpenFIPI(Уровень: Базовый)
# Определите количество шестизначных чисел, записанных
# в шестеричной системе счисления, в записи которых ровно одна цифра 2,
# при этом никакая нечётная цифра не стоит рядом с цифрой 2.
'''
cnt = 0
from itertools import product
for p in product('012345', repeat=6):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('2') == 1:
            if all('2'+x not in num for x in '135'):
                if all(x+'2' not in num for x in '135'):
                    cnt += 1
print(cnt)
'''



# № 8466 (Уровень: Средний)
# (В. Рыбальченко) Определите количество шестизначных чисел,
# записанных в семеричной системе счисления, которые не оканчиваются
# на цифры, меньшие 4, а также содержат поровну четных и нечетных цифр.
'''
cnt = 0
from itertools import product
for p in product('0123456', repeat=6):
    num = ''.join(p)
    if num[0] != '0':
        if num[-1] not in '0123':
            chet = [x for x in num if int(x) % 2 == 0]
            nechet = [x for x in num if x in '135']
            if len(chet) == len(nechet):
                cnt += 1
print(cnt)
'''


# № 8665 (Уровень: Средний)
# (М. Шагитов) Определите количество семизначных чисел,
# записанных в двенадцатеричной системе счисления, в записи
# которых ровно две цифры B, при этом чётные и нечётные цифры чередуются.
'''
cnt = 0
alp = '0123456789AB'
from itertools import product
for p in product('0123456789AB', repeat=7):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('B') == 2:
            for x in alp[0::2]:
                num = num.replace(x, '*')
            for x in alp[1::2]:
                num = num.replace(x, '+')
            if '++' not in num and '**' not in num:
                cnt += 1
print(cnt)
'''


# № 9831 Основная волна 27.06.23(Уровень: Базовый)
# Сколько существует шестнадцатеричных трёхзначных чисел,
# в которых все цифры различны и никакие две чётные или
# две нечётные цифры не стоят рядом?
'''
cnt = 0
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
from itertools import permutations
for p in permutations(alp[:16], r=3):
    num = ''.join(p)
    if num[0] != '0':
        if num[0] in alp[0::2] and num[1] in alp[1::2] and num[2] in alp[0::2]:
            cnt += 1
        if num[0] in alp[1::2] and num[1] in alp[0::2] and num[2] in alp[1::2]:
            cnt += 1
print(cnt)
'''

from itertools import permutations
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
cnt = 0
for p in permutations(alp[:16], r=5):
    num = ''.join(p)
    if num[0] != '0':
        if sorted(num)[::-1] == list(num):
            cnt += 1


for p in permutations(alp[:16], r=3):
    num = ''.join(p)
    if num[0] != '0':
        if num[0] > num[1] > num[2]:
            cnt += 1
print(cnt)

# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [1, 2, 5, 13, 14, 15, 16, 23, 19-21, 25]
# КЕГЭ = []
# todo на следующем уроке: 8, 9, 17, 24
# Степан и Дамир
