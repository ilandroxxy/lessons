# region Домашка: ******************************************************************

# № 23746 Демоверсия 2026 (Уровень: Базовый)
'''
n = 0
R = []
from itertools import product
for p in product(sorted('СТРОКА'), repeat=5):
    word = ''.join(p)
    n += 1
    if n % 2 == 0:
        if word[0]not in 'АСТ':
            if word.count('О') == 2:
                R.append(n)
print(max(R))
'''


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# Второй прототип:


# № 4258 / dev / inf06.2022(Уровень: Базовый)
'''
cnt = 0
from itertools import product
for p in product('ЛЕГКО', repeat=6):
    word = ''.join(p)
    if word.count('О') <= 1:
        if word[0] != 'Г':
            if word[-1] not in 'ЕО':
                print(word)
                cnt += 1
print(cnt)
'''


# № 2670 Пробный 02.2022 /dev/inf Base level(Уровень: Базовый)
'''
cnt = 0
from itertools import product
for p in product('СНЕГОВИК', repeat=5):
    word = ''.join(p)
    if word[0] in 'СНГВК' and word[-1] in 'СНГВК':
        cnt += 1
print(cnt)
'''


# № 2798 Статград 17.12.2021(Уровень: Базовый)
'''
R = []
from itertools import permutations
for p in permutations('СВЕТЛАНА', r=8):
    word = ''.join(p)
    if 'АА' not in word:
        R.append(word)
print(len(set(R)))
'''

# № 2854 Статград 08.02.2022(Уровень: Средний)
'''
R = []
from itertools import permutations
for p in permutations('РОСОМАХА', r=8):
    word = ''.join(p)
    w = word
    for x in 'РСМХ':
        w = w.replace(x, '*')
    for x in 'ОА':
        w = w.replace(x, '+')
    if '**' not in w and '++' not in w:
        R.append(word)
print(len(set(R)))
'''



# Третий прототип:

# № 27763 Апробация 04.03.26(Уровень: Базовый)
# Определите, сколько пятизначных чисел, записанных
# в семеричной системе счисления, содержат ровно одну
# цифру 0 и не более двух цифр 1.
'''
cnt = 0
from itertools import product
for p in product('0123456', repeat=5):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('0') == 1:
            if num.count('1') <= 2:
                cnt += 1
print(cnt)
'''


# № 27281 (Уровень: Базовый)
'''
cnt = 0
from itertools import product
for p in product('0123456789ABC', repeat=5):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('0') == 1:
            # if all(x not in num for x in '11 22 33 44 55 66 77 88 99 AA BB CC'.split()):
            if all(x*2 not in num for x in '0123456789ABC'):
                cnt += 1
print(cnt)

print('A' * 2)
'''


# № 21894 Открытый вариант 2025(Уровень: Базовый)
# Сколько существует десятичных четырёхзначных чисел,
# в которых все цифры различны и никакие две чётные
# или две нечётные цифры не стоят рядом?
'''
cnt = 0
from itertools import permutations
for p in permutations('0123456789', r=4):
    num = ''.join(p)
    if num[0] != '0':
        for x in '02468':
            num = num.replace(x, '*')
        for x in '13579':
            num = num.replace(x, '+')
        if '++' not in num and '**' not in num:
            cnt += 1
print(cnt)
'''


# № 18260 (Уровень: Базовый)
# (Л. Шастин) Определите количество 12-ричных
# шестизначных чисел, в записи которых содержится
# ровно одна цифра «B» и равное количество чётных
# и нечётных цифр.
'''
cnt = 0
from itertools import product
for p in product('0123456789AB', repeat=6):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('B') == 1:
            chet = [x for x in num if x in '02468A']
            # chet = [x for x in num if int(x, 2) % 2 == 0]
            nechet = [x for x in num if x not in '02468A']
            if len(chet) == len(nechet):
                cnt += 1
print(cnt)
'''


# № 17627 Основная волна 19.06.24(Уровень: Базовый)
# Определите количество 15-ричных пятизначных чисел,
# в записи которых ровно одна цифра 8 и не менее двух
# цифр с числовым значением, превышающим 9.
'''
cnt = 0
from itertools import product
for p in product('0123456789ABCDE', repeat=5):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('8') == 1:
            if len([x for x in num if x > '9']) >= 2:
                cnt += 1
print(cnt)
'''


# № 13870 (Уровень: Средний)
# (Л. Шастин) Сколько существует различных
# пятизначных чисел, записанных в восьмеричной
# системе счисления, в записи которых есть только
# три одинаковые цифры, причём стоящие рядом?

cnt = 0
from itertools import product
for p in product('01234567', repeat=5):
    num = ''.join(p)
    if num[0] != '0':
        if any(x*3 in num for x in '01234567'):
            copied1 = [x for x in num if num.count(x) == 1]
            copied3 = [x for x in num if num.count(x) == 3]
            if len(copied3) == 3 and len(copied1) == 2:
                print(num)
                cnt += 1
print(cnt)







# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [5, 8, 13, 14, 15, 16, 19-21, 23, 25]
# КЕГЭ = []
# todo на следующем уроке: 9, 17
