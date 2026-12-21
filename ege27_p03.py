# region Домашка: ******************************************************************

'''
from functools import *
@lru_cache(None)
def F(n):
    if n <= 2:
        return 2
    if n > 2:
        return F(n-1)+F(n-2)+(-1) ** n * n

for i in range(2040):
    F(i)

print(F(2034)-F(2033)-F(2031)-F(2030))
'''


# № 25398 (Уровень: Средний)
# (Р. Косов) Алгоритм вычисления функций
# F(n) и G(n), где n - целое число, задан следующими соотношениями:
# F(n)=F(n−6)+2048, если n>30;
# F(n)=3×(G(n−5)+13), если n≤30;
# G(n)=2×n+50, если n≥221337;
# G(n)=G(n+11)−48, если n<221337.
# Чему равно значение функции F(5078)?
'''
from functools import *

@lru_cache(None)
def F(n):
    if n > 30:
        return F(n - 6) + 2038
    if n <= 30:
        return 3 * (G(n - 5) + 13)

@lru_cache(None)
def G(n):
    if n >= 221337:
        return 2 * n + 50
    if n < 221337:
        return G(n + 11) - 48


for i in range(222000-1, -1, -1):
    G(i)

for i in range(5500):
    F(i)

print(F(5078))
'''

# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# № 31505 Демоверсия 2027(Уровень: Базовый)

# Все пятибуквенные слова, составленные из букв А, К, Ц, Е, Н, Т, записаны в алфавитном порядке и пронумерованы.
# Вот начало списка:
# 1. ААААА
# 2. ААААЕ
# 3. ААААК
# 4. ААААН
# 5. ААААТ
# 6. ААААЦ
# ……
# Определите, под каким номером в этом списке стоит первое слово
# с чётным номером, которое не начинается с букв А, Е или К и
# при этом содержит в своей записи не менее одной буквы Т.
'''
s = sorted('АКЦЕНТ')
n = 0
for a1 in s:
    for a2 in s:
        for a3 in s:
            for a4 in s:
                for a5 in s:
                    a = a1 + a2 + a3 + a4 + a5
                    n += 1
                    if n % 2 == 0:
                        if (a[0] != "А" and a[0] != "Е" and a[0] != "К"):
                            if a.count("Т") >= 1:
                                print(n)

R = []
n = 0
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

R = []
n = 0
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
R = []
n = 0
from itertools import product
for p in product(sorted('СОЛНЦЕ'), repeat=6):
    word = ''.join(p)
    n += 1
    if n % 2 != 0:
        if word[0] not in 'НЦ':
            if word.count('Н') == 1 and word.count('Ц') == 1:
                R.append(n)
print(max(R))




from itertools import product
for n, p in enumerate(product(sorted('СОЛНЦЕ'), repeat=6), 1):
    word = ''.join(p)
    if n % 2 != 0:
        if word[0] not in 'НЦ':
            if word.count('Н') == 1 and word.count('Ц') == 1:
                print(n)
'''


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

for p in permutations('abc', r=3):
    word = ''.join(p)
    print(p, word)
    # ('a', 'b', 'c') abc
    # ('a', 'c', 'b') acb
    # ('b', 'a', 'c') bac
    # ('b', 'c', 'a') bca
    # ('c', 'a', 'b') cab
    # ('c', 'b', 'a') cba
'''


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



# № 17627 Основная волна 19.06.24(Уровень: Базовый)
# Определите количество 15-ричных пятизначных чисел, в записи которых
# ровно одна цифра 8 и не менее двух цифр с числовым значением, превышающим 9.
'''
cnt = 0
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
from itertools import product
for p in product(alp[:15], repeat=5):
    num = ''.join(p)
    if num[0] != '0':
        if num.count('8') == 1:
            if len([x for x in num if x > '9']) >= 2:
                cnt += 1
print(cnt)
'''


# № 16374 ЕГКР 27.04.24(Уровень: Базовый)
# Сколько существует семизначных семеричных чисел, которые содержат в своей
# записи ровно две чётные цифры?
'''
cnt = 0
from itertools import product
for p in product('0123456', repeat=7):
    num = ''.join(p)
    if num[0] != '0':
        chet = [x for x in num if x in '0246']
        if len(chet) == 2:
            cnt += 1
print(cnt)
'''


# № 14413 (Уровень: Базовый)
# (Л. Шастин) Леонид составляет коды перестановкой букв слова СОРТИРОВКА.
# При этом в кодах никакие три согласные или три гласные буквы не должны
# стоять рядом. Сколько различных кодов может составить Леонид?
'''
R = []
from itertools import permutations
for p in permutations('СОРТИРОВКА'):
    word = ''.join(p)
    w = word
    for x in 'ОИА':
        w = w.replace(x, '*')
    for x in 'СРТВК':
        w = w.replace(x, '+')
    if '***' not in w and '+++' not in w:
        R.append(word)
print(len(set(R)))
'''


# № 14412 (Уровень: Базовый)
# (Л. Шастин) Вася составляет 6-буквенные слова, в которых могут быть
# использованы только буквы А, Л, Г, О, Р, И, Т, М, причём буква Л используется
# не более одного раза. Каждая из других допустимых букв может встречаться в
# слове любое количество раз или не встречаться совсем. Слово не должно
# начинаться с буквы Р и оканчиваться согласными буквами. Словом считается
# любая допустимая последовательность букв, не обязательно осмысленная.
# Сколько существует таких слов, которые может написать Вася?
'''
cnt = 0
from itertools import product
for p in product('АЛГОРИТМ', repeat=6):
    word = ''.join(p)
    if word.count('Л') <= 1:
        if word[0] != 'Р':
            if word[-1] not in 'ЛГРТМ':
                cnt += 1
print(cnt)
'''



# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [2, 3, 5, 7, 8, 11, 10, 13, 15, 16, 19-21, 23]
# КЕГЭ = []
# todo на следующем уроке: 14
