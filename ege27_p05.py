# region Домашка: ******************************************************************


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# № 31506 Демоверсия 2027(Уровень: Базовый)
'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    copied1 = [x for x in M if M.count(x) == 1]
    if len(copied1) == len(M):
        if 2 * (max(M) + min(M)) > sum(M) - max(M) - min(M):
            cnt += 1
print(cnt)

cnt = 0
for s in open('files/9.csv'):
    M = sorted([int(x) for x in s.split(',')])
    if len(M) == len(set(M)):
        if 2 * (M[0] + M[-1]) > M[1] + M[2] + M[3]:
            cnt += 1
print(cnt)
'''
from multiprocessing.resource_sharer import stop

# № 31217 Резерв 22.06.26(Уровень: Базовый)
'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    copied1 = [x for x in M if M.count(x) == 1]
    copied2 = [x for x in M if M.count(x) == 2]
    if len(copied1) == 2 and len(copied2) == 4:
        if sum(copied2) > sum(copied1):
            cnt += 1
print(cnt)
'''



# № 29962 Апробация 14.05.26(Уровень: Базовый)
'''
n = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    n += 1
    copied1 = [x for x in M if M.count(x) == 1]
    copied3 = [x for x in M if M.count(x) == 3]
    if len(copied1) == 4 and len(copied3) == 3:
        if sum(copied1) / len(copied1) > copied3[0]:
            print(n)
'''



# № 28930 ЕГКР 18.04.26(Уровень: Базовый)
# Откройте файл электронной таблицы, содержащей в каждой
# строке пять целых чисел. Определите количество строк таблицы,
# для которых выполнены оба условия:
# - в строке все числа расположены в порядке возрастания;
# - сумма минимального и максимального чисел строки не больше
# суммы оставшихся трёх её чисел.
'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    if M[0] < M[1] < M[2] < M[3] < M[4]:
        A = sorted(M)
        if A[0] + A[-1] <= A[1] + A[2] + A[3]:
            cnt += 1
print(cnt)
'''

# № 29341 Открытый вариант 2026(Уровень: Базовый)
#  Определите количество строк таблицы, содержащих числа,
#  для которых выполнены оба условия:
# – наибольшее из четырёх чисел меньше суммы трёх других;
# – четыре числа нельзя разбить на две пары чисел с равными суммами.

cnt = 0
from itertools import permutations
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    if max(M) < sum(M) - max(M):
        if all(p[0] + p[1] != p[2] + p[3] for p in permutations(M, r=4)):
            cnt += 1
print(cnt)








# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [5, 8, 9, 13, 14, 15, 16, 19-21, 23, 25]
# КЕГЭ = []
# todo на следующем уроке: 17, 24
# Полина и Вика
