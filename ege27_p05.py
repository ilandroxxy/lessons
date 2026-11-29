# region Домашка: ******************************************************************


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************

# Первый прототип:

# № 31505 Демоверсия 2027(Уровень: Базовый)

# Вариант 1
'''
n = 0
R = []
s = sorted('АКЦЕНТ')
for a in s:
    for b in s:
        for c in s:
            for d in s:
                for e in s:
                    word = a + b + c + d + e
                    n += 1
                    if n % 2 == 0:
                        if a not in 'АЕК':
                            if word.count('Т') >= 1:
                                R.append(n)
print(min(R))
'''

# Вариант 2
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

'''
ip = '32.55.123.2'
print(ip.split('.'))  # ['32', '55', '123', '2']

IP = ['32', '55', '123', '2']
print(''.join(IP))  # 32551232
print(','.join(IP))  # 32,55,123,2
print(' '.join(IP))  # 32 55 123 2
print('*_*'.join(IP))  # 32*_*55*_*123*_*2
'''

'''
for p in product('abc', repeat=2):
    print(p)
    # ('a', 'a')
    # ('a', 'b')
    # ('a', 'c')
    # ('b', 'a')
    # ('b', 'b')
    # ('b', 'c')
    # ('c', 'a')
    # ('c', 'b')
    # ('c', 'c')

for p in permutations('aabc', r=2):
    print(p)
    # ('a', 'a')
    # ('a', 'b')
    # ('a', 'c')
    # ('a', 'a')
    # ('a', 'b')
    # ('a', 'c')
    # ('b', 'a')
    # ('b', 'a')
    # ('b', 'c')
    # ('c', 'a')
    # ('c', 'a')
    # ('c', 'b')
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
            if word.count('Ц') == 1 and word.count('Н') == 1:
                R.append(n)
print(max(R))
'''

# Второй прототип:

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



# № 11201 (Уровень: Средний)
'''
cnt = 0
from itertools import permutations
for p in permutations("ПАЙТОН", r=6):
    word = ''.join(p)

    summa = 0
    for i in range(len(word)):
        if word[i] in 'ОА':
            summa += (i+1)
    if summa == 6:
        cnt += 1
print(cnt)
'''

# № 8417 (Уровень: Базовый)
'''
cnt = 0
from itertools import permutations
for p in permutations('ЯРОСЛАВ', r=5):
    word = ''.join(p)
    glas = [x for x in word if x in 'ЯОА']
    sogl = [x for x in word if x not in 'ЯОА']
    if len(sogl) > len(glas):
        if all(pair not in word for pair in 'ЯО ОЯ ЯА АЯ ОА АО'.split()):
            cnt += 1
print(cnt)
'''



# Третий прототип:

# № 27763 Апробация 04.03.26(Уровень: Базовый)

# № 27281(Уровень: Базовый)


# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [5, 8, 13, 14, 15, 16, 19-21, 23, 25]
# КЕГЭ = []
# todo на следующем уроке: 9, 17
