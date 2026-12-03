# region Домашка: ******************************************************************

# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# Прототип номер 1

'''
from itertools import product, permutations

for p in permutations('abc', r=2):
    word = ''.join(p)
    print(p, word)
    # ('a', 'b') ab
    # ('a', 'c') ac
    # ('b', 'a') ba
    # ('b', 'c') bc
    # ('c', 'a') ca
    # ('c', 'b') cb

print('------------')

for p in product('abc', repeat=2):
    word = ''.join(p)
    print(p, word)
    # ('a', 'a') aa
    # ('a', 'b') ab
    # ('a', 'c') ac
    # ('b', 'a') ba
    # ('b', 'b') bb
    # ('b', 'c') bc
    # ('c', 'a') ca
    # ('c', 'b') cb
    # ('c', 'c') cc
'''


# № 31505 Демоверсия 2027(Уровень: Базовый)
'''
n = 0
R = []
from itertools import product
for p in product(sorted('АКЦЕНТ'), repeat=5):
    word = ''.join(p)
    n += 1
    if n % 2 == 0:
        if word[0] not in 'АЕК':
            if word.count('Т') >= 1:
                R.append(n)
print(min(R))
'''


# № 31354 Пересдача 08.07.26(Уровень: Базовый)
'''
n = 0
R = []
from itertools import product
for p in product(sorted('СОЛНЦЕ'), repeat=6):
    word = ''.join(p)
    n += 1
    if n % 2 != 0:
        if word[0] not in 'ЦН':
            if word.count('Н') == 1 and word.count('Ц') == 1:
                R.append(n)
print(max(R))
'''


# № 21703 ЕГКР 19.04.25(Уровень: Базовый)
# Все шестибуквенные слова, в составе которых могут быть
# только буквы П, О, Б, Е, Д, А, записаны в алфавитном порядке
# и пронумерованы начиная с 1.
# Ниже приведено начало списка.
# 1. AAAAAA
# 2. АААААБ
# 3. АААААД
# 4. AAAAAE
# 5. АААААО
# 6. АААААП
# ...
# Определите последний чётный номер слова, которое начинается
# с буквы О и в котором каждая буква встречается ровно один раз.
'''
n = 0
R = []
from itertools import product
for p in product(sorted('ПОБЕДА'), repeat=6):
    word = ''.join(p)
    n += 1
    if n % 2 == 0:
        if word[0] == 'О':
            if len(word) == len(set(word)):
                R.append(n)
print(max(R))
'''




# Прототип номер 2


# № 21407 Досрочная волна 2025(Уровень: Базовый)
'''
cnt = 0
from itertools import product
for p in product('ДГИАШЭ', repeat=5):
    word = ''.join(p)
    if word[0] not in 'ИАЭ':
        if word[-1] in 'ИАЭ':
            cnt += 1
print(cnt)
'''

# № 19480 (Уровень: Средний)
# (Л. Шастин) Леонид составляет коды перестановкой
# букв слова ПАРИЖАНКА. При этом в этих кодах ровно
# один раз встречаются две идущие подряд гласные буквы.
# Сколько различных кодов может составить Леонид?
'''
R = []
from itertools import permutations
for p in permutations('ПАРИЖАНКА'):
    word = ''.join(p)
    w = word
    w = w.replace('И', 'А')
    if w.count('АА') == 1 and 'ААА' not in w:
        R.append(word)
print(len(set(R)))
'''


# № 18942 (Уровень: Базовый)
'''
cnt = 0
from itertools import product
for p in product('ДОНИСЙ', repeat=6):
    word = ''.join(p)
    if ('Д' in word) + ('Н' in word) == 1:
        if all(x * 2 not in word for x in 'ДОНИСЙ'):
            cnt += 1
print(cnt)
'''


# Прототип номер 3

# № 18260 (Уровень: Базовый)
# (Л. Шастин) Определите количество 12-ричных шестизначных чисел,
# в записи которых содержится ровно одна цифра «B» и равное количество
# чётных и нечётных цифр.
'''
cnt = 0
from itertools import product
for p in product('0123456789AB', repeat=6):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('B') == 1:
            chet = [x for x in num if x in '02468A']
            nechet = [x for x in num if x not in '02468A']
            if len(chet) == len(nechet):
                cnt += 1
print(cnt)
'''

# № 17862 Демоверсия 2025(Уровень: Базовый)
# Определите количество 12-ричных пятизначных чисел, в записи
# которых ровно одна цифра 7 и не более трёх цифр с числовым
# значением, превышающим 8.
'''
cnt = 0
from itertools import product
for p in product('0123456789AB', repeat=5):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('7') == 1:
            if len([x for x in num if x > '8']) <= 3:
                cnt += 1
print(cnt)
'''


# № 17798 (Уровень: Базовый)
# (В. Зарянкин) Все четырёхбуквенные слова, в составе которых
# могут быть только русские буквы М, И, Н, У, С, записаны в
# алфавитном порядке и пронумерованы начиная с 1.
# Вот начало списка:
# 1. ИИИИ
# 2. ИИИМ
# 3. ИИИН
# 4. ИИИС
# 5. ИИИУ

# Под каким номером в списке идёт последнее слово, в
# котором согласных букв не меньше, чем гласных?
'''
n = 0
R = []
from itertools import product
for p in product(sorted(set('МИНУС')), repeat = 4):
    word = ''.join(p)
    n += 1
    sogl = [x for x in word if x in 'МНС']
    glas = [x for x in word if x in 'ИУ']
    if len(sogl) >= len(glas):
        R.append(n)
print(max(R))
'''

# № 17799 (Уровень: Средний)
# (В. Зарянкин) Все четырёхбуквенные слова, в составе
# которых могут быть только русские буквы А, Р, Г, У, М, Е, Н, Т,
# записаны в алфавитном порядке и пронумерованы начиная с 1.
# Вот начало списка:

# 1. АААА
# 2. АААГ
# 3. АААЕ
# 4. АААМ
# 5. АААН
# ...

# Под каким номером в списке идёт последнее слово, в котором
# все буквы различны и все символы располагаются в алфавитном порядке?
'''
n = 0
R = []
from itertools import product
for p in product(sorted('АРГУМЕНТ'), repeat = 4):
    word = ''.join(p)
    n += 1
    if len(word) == len(set(word)):
        if sorted(word) == list(word):
            R.append(n)
print(max(R))
'''

# № 17521 Основная волна 07.06.24(Уровень: Базовый)
# Определите количество восьмеричных пятизначных чисел,
# которые не начинаются с нечётных цифр, не оканчиваются
# цифрами 2 или 6, а также содержат не более двух цифр 7.
'''
cnt = 0
from itertools import product
for p in product(sorted('01234567'), repeat = 5):
    num = ''.join(p)
    if num[0] not in '013579':
        if num[-1] not in '26':
            if num.count('7') <= 2:
                cnt += 1
print(cnt)
'''


# № 17627 Основная волна 19.06.24(Уровень: Базовый)
# Определите количество 15-ричных пятизначных чисел, в записи
# которых ровно одна цифра 8 и не менее двух цифр с числовым
# значением, превышающим 9.
'''
cnt=0
from itertools import product
for p in product('0123456789ABCDE', repeat = 5):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('8') == 1:
            if len([x for x in num if x > '9']) >= 2:
                cnt +=1
print(cnt)
'''

# № 13870 (Уровень: Средний)
# (Л. Шастин) Сколько существует различных пятизначных чисел,
# записанных в восьмеричной системе счисления, в записи которых
# есть только три одинаковые цифры, причём стоящие рядом?
'''
cnt = 0
from itertools import product
for p in product('01234567', repeat = 5):
    num = ''.join(p)
    if num[0] != '0':
        if any(x*3 in num for x in num):
            copied1 = [x for x in num if num.count(x) == 1]
            copied3 = [x for x in num if num.count(x) == 3]
            if len(copied3) == 3 and len(copied1) == 2:
                cnt += 1
print(cnt)
'''


# № 12462 PRO100 ЕГЭ 29.12.23(Уровень: Базовый)
# Сколько существует различных трёхзначных и пятизначных чисел,
# записанных в шестнадцатеричной системе счисления, в записи
# которых цифры следуют слева направо в строго убывающем порядке?

cnt = 0
from itertools import product

for p in product('0123456789ABCDEF', repeat = 3):
    num = ''.join(p)
    if num[0] != '0':
        if all(num[i] > num[i + 1] for i in range(3-1)):
            cnt += 1

for p in product('0123456789ABCDEF', repeat = 5):
    num = ''.join(p)
    if num[0] != '0':
        if all(num[i] > num[i + 1] for i in range(5-1)):
            cnt += 1
print(cnt)


# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [8, 15, 16, 17, 19-21, 23, 25]
# КЕГЭ = []
# todo на следующем уроке: 9
