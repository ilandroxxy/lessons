# region Домашка: ******************************************************************

# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(';')]
    if ....:
        cnt += 1
print(cnt)

n = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(';')]
    n += 1
    if ....:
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


# https://education.yandex.ru/ege/inf/task/589b20f9-9916-4971-bd8a-5123b74eac00
'''
cnt = 0
for s in open('files/9.csv'):
    M = [int(x) for x in s.split(';')]
    copied1 = [x for x in M if M.count(x) == 1]
    copied2 = [x for x in M if M.count(x) == 2]
    if len(copied1) == 3 and len(copied2) == 4:
        if sum(copied1) / len(copied1) <= sum(M) / len(M):
            cnt += 1
print(cnt)
'''


# https://education.yandex.ru/ege/inf/task/0f1bb8de-fe34-40c1-a82e-8d012e8519dc
'''
cnt = 0
for s in open('files/9.csv'):
    M = sorted([int(x) for x in s.split(';')])
    if (max(M) + min(M)) ** 2 > (M[1] **2 + M[2] ** 2  + M[3] ** 2):
        cnt += 1
print(cnt)
'''


# https://education.yandex.ru/ege/inf/task/0f1bb8de-fe34-40c1-a82e-8d012e8519dc
'''
cnt = 0
for s in open('files/9.csv'):
    M = sorted([int(x) for x in s.split(',')])
    print(M)
    A = [x for x in M if abs(x) % 10 == 3]
    P = [x for x in M if x > 0]
    O = [x for x in M if x < 0]
    if len(A) == 3:
        if sum(P) ** 2 < sum(O) ** 2:
            cnt += 1
print(cnt)
'''


# https://education.yandex.ru/ege/inf/task/0cee3383-2699-4e0d-a2f1-5f50a85ad086


cnt = 0
from itertools import permutations
for s in open('files/9.csv'):
    M = sorted([int(x) for x in s.split(';')])
    if max(M) < sum(M) - max(M):
        if any(p[0] + p[1] == p[2] + p[3] for p in permutations(M, r=4)):
            cnt += 1
print(cnt)


# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [8, 9, 15, 16, 17, 19-21, 23, 25]
# КЕГЭ = []
# todo на следующем уроке:
