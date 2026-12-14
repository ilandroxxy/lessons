# region Домашка: ******************************************************************



# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# 33415
'''
s = open('files/24.txt').readline()
s = s.split('BC')
mini = 10**8
for i in range(len(s)-2998):
    r = 'BC' + 'BC'.join(s[i:i+2999]) + 'BC'
    mini = min(mini, len(r))
print(mini)
'''


# № 31132 Основная волна 18.06.26(Уровень: Средний)
'''
from math import dist
clustersA = [[], []]
paramsA = [[], []]

for s in open('files/27A.txt'):
    s = s.replace(',', '.')
    M = [x for x in s.split()]
    x, y = [float(i) for i in M[:2]]
    z = M[-1]
    if y > 15:
        clustersA[0].append([x, y])
        paramsA[0].append(z)
    else:
        clustersA[1].append([x, y])
        paramsA[1].append(z)

def center(cl):
    R = []
    for p in cl:
        summa = 0
        for g in cl:
            summa += dist(p, g)
        R.append([summa, p])
    return min(R)[1]

def A(cl, p, cent):
    cnt = 0
    for i in range(len(cl)):
        if 'M' in p[i] and 'III' in p[i]:
            if dist(cent, cl[i]) <= 1.0:
                cnt += 1
    return cnt

if len(clustersA[0]) < len(clustersA[1]):
    A1 = A(clustersA[0], paramsA[0], center(clustersA[0]))
else:
    A1 = A(clustersA[1], paramsA[1], center(clustersA[1]))

A2 = dist(center(clustersA[0]), center(clustersA[1]))
print(int(A1), int(A2 * 10000))
'''

from math import dist
clustersB = [[], [], []]
paramsB = [[], [], []]

for s in open('files/27B.txt'):
    s = s.replace(',', '.')
    M = [x for x in s.split()]
    x, y = [float(i) for i in M[:2]]
    z = M[-1]
    if y > 22:
        clustersB[0].append([x, y])
        paramsB[0].append(z)
    elif y < 22 and x < 20:
        clustersB[1].append([x, y])
        paramsB[1].append(z)
    else:
        clustersB[2].append([x, y])
        paramsB[2].append(z)


def center(cl):
    R = []
    for p in cl:
        summa = 0
        for g in cl:
            summa += dist(p, g)
        R.append([summa, p])
    return min(R)[1]

def B1(cl, p, cent):
    R = []
    for i in range(len(cl)):
        if 'O' in p[i] and 'III' in p[i]:
            R.append(dist(cent, cl[i]))
    return min(R)

B1 = B1(clustersB[2], paramsB[2], center(clustersB[2]))


def B2(cl, p):
    cnt = 0
    for i in range(len(cl)):
        if 'G' in p[i] and 'V' in p[i] and 'I' not in p[i]:
            cnt += 1
    return cnt

print(int(B1 * 10000), max([B2(clustersB[i], paramsB[i]) for i in range(0, 2+1)]))



# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [16, 22, 23, 24, 25]
# КЕГЭ = []
# todo на следующем уроке: 27
# todo рассмотреть № 33418 ЕГКР 12.12.26(Уровень: Средний) + 10 минут