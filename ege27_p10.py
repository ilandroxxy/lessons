# region Домашка: ******************************************************************



# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************

'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    if :
        cnt += 1
print(cnt)


n = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    n += 1
    if :
        print(n)
'''



# № 31506 Демоверсия 2027(Уровень: Базовый)
'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    if len(M) == len(set(M)):
        if 2 * (min(M) + max(M)) > sum(M) - min(M) - max(M):
            cnt += 1
print(cnt)

cnt = 0
for s in open('files/9.csv'):
    M = sorted([int(x) for x in s.split(',')])
    copied1 = [x for x in M if M.count(x) == 1]
    if len(copied1) == len(M):
        if 2 * (M[0] + M[-1]) > M[1] + M[2] + M[3]:
            cnt += 1
print(cnt)
'''


# https://education.yandex.ru/ege/inf/task/679cf8d3-a852-4dc0-a42f-e8b4825ea271

'''
n = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(';')]
    n += 1
    copied1 = [x for x in M if M.count(x) == 1]
    copied2 = [x for x in M if M.count(x) == 2]
    copied3 = [x for x in M if M.count(x) == 3]
    if len(copied1) == 3 and len(copied3) == 3 and len(copied2) == 2:
        if copied3[0] > copied2[0]:
            print(n)
'''
# print(3319)


# https://education.yandex.ru/ege/inf/task/342217d2-3e89-4933-a422-940d9668bfa3
'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(';')]
    copied1 = [x for x in M if M.count(x) == 1]
    copied3 = [x for x in M if M.count(x) == 3]
    if len(copied3) == 3 and len(copied1) == 3:
        if sum(copied3) ** 2 > sum(copied1) ** 2:
            cnt += 1
print(cnt)
'''


# https://education.yandex.ru/ege/inf/task/cecbe39b-e6f6-479b-b23b-b0261ac504fe
'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    copied1 = [x for x in M if M.count(x) == 1]
    copied2 = [x for x in M if M.count(x) == 2]
    if len(copied2) == 4 and len(copied1) == 3:
        if sum(copied2) / len(copied2) < sum(M) / len(M):
            cnt += 1
print(cnt)
'''


# https://education.yandex.ru/ege/inf/task/1db660ae-e018-4537-be70-be01199dfa29
'''
cnt = 0
from itertools import permutations
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(',')]
    if (max(M) + min(M)) % 3 == 0:
        if any(p[0] - p[1] == p[2] - p[3] for p in permutations(M, r=4)):
            cnt += 1
print(cnt)
'''


# https://education.yandex.ru/ege/inf/task/0cee3383-2699-4e0d-a2f1-5f50a85ad086
# наибольшее из четырёх чисел меньше суммы трёх других;
# четыре числа можно разбить на две пары чисел с равными суммами.
'''
cnt = 0
from itertools import permutations
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(';')]
    if max(M) <  sum(M) - max(M):
        if any(p[0] + p[1] == p[2] + p[3] for p in permutations(M, r=4)):
            cnt += 1
print(cnt)
'''

# https://education.yandex.ru/ege/inf/task/dcf64491-b2a9-43d3-8307-3d9aad5e7fe4
# в строке все числа различны;
# количество чётных чисел превышает количество нечётных чисел.
'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(';')]
    if len(M) == len(set(M)):
        chet = [x for x in M if x % 2 == 0]
        nechet = [x for x in M if x % 2 != 0]
        if len(chet) > len(nechet):
            cnt += 1
print(cnt)
'''



# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [8, 9, 10, 15, 16, 23, 19-21]
# КЕГЭ = []
# todo на следующем уроке: 17, 25, 13

# 2, 5, 18