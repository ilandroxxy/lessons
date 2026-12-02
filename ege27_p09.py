# region Домашка: ******************************************************************


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


'''
from itertools import product, permutations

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

print('-------')

for p in permutations('abc', r=2):
    word = ''.join(p)
    print(p, word)
    # ('a', 'b') ab
    # ('a', 'c') ac
    # ('b', 'a') ba
    # ('b', 'c') bc
    # ('c', 'a') ca
    # ('c', 'b') cb
'''




# Первый прототип

# № 23746 Демоверсия 2026(Уровень: Базовый)
# Все пятибуквенные слова, составленные из букв С, Т, Р, О, К, А,
# записаны в алфавитном порядке и пронумерованы.
# 1. ААААА
# 2. ААААК
# 3. ААААО
# 4. ААААР
# 5. ААААС
# 6. ААААТ
# Определите, под каким номером в этом списке стоит
# последнее слово с чётным номером, которое не начинается
# с букв А, С или Т и при этом содержит в своей записи
# ровно две буквы О.
'''
n = 0
R = []
from itertools import product
for p in product(sorted('СТРОКА'), repeat=5):
    word = ''.join(p)
    n += 1
    if n % 2 == 0:
        if word[0] not in 'АСТ':
            if word.count('О') == 2:
                R.append(n)
print(max(R))
'''


# № 23192 Основная волна 10.06.25(Уровень: Базовый)
# Все шестибуквенные слова, составленные из букв Т, Е, О, Р, И, Я,
# записаны в алфавитном порядке и пронумерованы.
# Вот начало списка:
# 1. EEEEEE
# 2. ЕЕЕЕЕИ
# 3. EEEEEO
# 4. EEEEEP
# 5. EEEEET
# 6. ЕЕЕЕЕЯ
# Определите, под каким номером в этом списке стоит последнее
# слово с нечётным номером, которое не начинается
# с букв Р, Т или Я и при этом содержит в своей записи
# не менее двух букв И.
'''
n = 0
R = []
from itertools import product
for p in product(sorted('ТЕОРИЯ'), repeat=6):
    word = ''.join(p)
    n += 1
    if n % 2 != 0:
        if word[0] not in 'РТЯ':
            if word.count('И') >= 2:
                R.append(n)
print(max(R))
'''


# № 21703 ЕГКР 19.04.25(Уровень: Базовый)
# Все шестибуквенные слова, в составе которых могут быть
# только буквы П, О, Б, Е, Д, А, записаны в алфавитном
# порядке и пронумерованы начиная с 1.
# Ниже приведено начало списка.
# 1. AAAAAA
# 2. АААААБ
# 3. АААААД
# 4. AAAAAE
# 5. АААААО
# 6. АААААП
# ...
# Определите последний чётный номер слова, которое
# начинается с буквы О и в котором каждая буква встречается
# ровно один раз.
'''
n = 0
R = []
from itertools import product
for p in product(sorted('ПОБЕДА'), repeat=6):
    word = ''.join(p)
    n += 1
    if n % 2 == 0:
        if word[0] == 'О':
            # copied1 = [x for x in word if word.count(x) == 1]
            # if len(copied1) == len(word):
            if len(word) == len(set(word)):
                R.append(n)
print(max(R))
'''




# Второй прототип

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




# № 5218 (Уровень: Базовый)
'''
cnt = 0
from itertools import product
for p in product('АРБУЗ', repeat=6):
    word = ''.join(p)
    if word.count('А') == 3:
        if 'АА' in word and 'ААА' not in word:
            cnt += 1
print(cnt)
'''


# № 4957 (Уровень: Базовый)
'''
R = []
from itertools import permutations
for p in permutations('АНАСТАСИЯ', r=9):
    word = ''.join(p)
    w = word
    for x in 'АИЯ':
        w = w.replace(x, '*')
    for x in 'СТН':
        w = w.replace(x, '+')
    if ('+++' in w) + ('***' in w) in (0, 1):
        R.append(word)
print(len(set(R)))


s = '2112211212'
s = s.replace('2', '+')
print(s)  # +11++11+1+
'''


# Третий прототип


# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [1, 2, 5, 13, 14, 15, 16, 23, 19-21, 25]
# КЕГЭ = []
# todo на следующем уроке: 8, 9, 17, 24
# Степан и Дамир
