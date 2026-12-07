# region Домашка: ******************************************************************



# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# № 31163 Основная волна 19.06.26(Уровень: Средний)

# Файл А
'''
# Подключение библиотеки для поиска расстояния между двумя точкам
from math import dist

# Создаем два отдельных списка для хранения координат и параметров двух кластеров из файла А
clustersA = [[], []]
paramsA = [[], []]

# Считываем содержимое файла А и распределеяем координаты и параметры по разным кластерам
for s in open('files/27A.txt'):
    s = s.replace(',', '.')
    M = [i for i in s.split()]
    x, y = [float(i) for i in M[:-1]]
    z = M[-1]
    if y > x + 1:
        clustersA[0].append([x, y])
        paramsA[0].append(z)
    elif y < x + 1:
        clustersA[1].append([x, y])
        paramsA[1].append(z)


# Универсальная функция поиска центра кластерв
# Взяли точку P пробежали все другие точки кластера G
# и ищем сумму расстояний от выбранной точки P до других точек G
# Если нашли минимальну сумму, то эта точка P - центр кластера
def center(cl):
    R = []
    for p in cl:
        summa = 0
        for g in cl:
            summa += dist(p, g)
        R.append([summa, p])
    return min(R)[1]

# Это мы нашли два центра для первого и второго кластеров файла А
print(center(clustersA[0]))  # [2.6429, 5.14992]
print(center(clustersA[1]))  # [5.83222, 4.3391]

# Это отдельная функция для поиска расстояний от центра кластера до всех его оранжевых гигантов
def A(cl, p, cen):
    R = []
    for i in range(len(p)):
        if 'K' in p[i] and 'III' in p[i]:
            R.append(dist(cen, cl[i]))
    return min(R)


A1 = A(clustersA[0], paramsA[0], center(clustersA[0]))  # 0.0765952
# print(A(clustersA[1], paramsA[1], center(clustersA[1])))  # 0.131568

A2 = dist([-1, -2], [2.6429, 5.14992]) + dist([-1, -2], [5.83222, 4.3391])
print(int(A1 * 10000), int(A2 * 10000))
'''


'''
from math import dist

clustersB = [[], [], []]
paramsB = [[], [], []]


for s in open('files/27B.txt'):
    s = s.replace(',', '.')
    M = [i for i in s.split()]
    x, y = [float(i) for i in M[:-1]]
    z = M[-1]
    if y > x and y < -2 * x + 12:
        clustersB[0].append([x, y])
        paramsB[0].append(z)
    elif y > 4.5:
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

print(center(clustersB[0]))  # [1.58001, 3.55172]
print(center(clustersB[1]))  # [4.25407, 6.56502]
print(center(clustersB[2]))  # [4.72334, 2.6616]

def B(cl, p, cen):
    R = []
    for i in range(len(p)):
        if 'K' in p[i] and 'III' in p[i]:
            R.append(cl[i])
    return len(R)

print(B(clustersB[0], paramsB[0], center(clustersB[0])))  # 34
print(B(clustersB[1], paramsB[1], center(clustersB[1])))  # 59
print(B(clustersB[2], paramsB[2], center(clustersB[2])))  # 46

B1, B2 = [1.58001, 3.55172]
print(int(abs(B1) * 10000), int(abs(B2) * 10000))  # 15800 35517

'''



# № 31163 Основная волна 19.06.26(Уровень: Средний)
'''
from math import dist

clustersA = [[], []]
paramsA = [[], []]

for s in open('files/27A.txt'):
    s = s.replace(',', '.')
    M = [i for i in s.split()]
    x, y = [float(i) for i in M[:-1]]
    z = M[-1]
    if y > x + 1:
        clustersA[0].append([x, y])
        paramsA[0].append(z)
    elif y < x + 1:
        clustersA[1].append([x, y])
        paramsA[1].append(z)

clustersB = [[], [], []]
paramsB = [[], [], []]


for s in open('files/27B.txt'):
    s = s.replace(',', '.')
    M = [i for i in s.split()]
    x, y = [float(i) for i in M[:-1]]
    z = M[-1]
    if y > x and y < -2 * x + 12:
        clustersB[0].append([x, y])
        paramsB[0].append(z)
    elif y > 4.5:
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


def F(cl, p, cen):
    R = []
    for i in range(len(p)):
        if 'K' in p[i] and 'III' in p[i]:
            R.append(dist(cen, cl[i]))
    return [min(R), len(R)]

# Файл A
A1 = F(clustersA[0], paramsA[0], center(clustersA[0]))[0]  # 0.0765952
print(A1)
# print(F(clustersA[1], paramsA[1], center(clustersA[1]))[0])  # 0.131568

A2 = dist([-1, -2], [2.6429, 5.14992]) + dist([-1, -2], [5.83222, 4.3391])
print(int(A1 * 10000), int(A2 * 10000))

# Файл B
print(center(clustersB[0]))  # [1.58001, 3.55172]
print(center(clustersB[1]))  # [4.25407, 6.56502]
print(center(clustersB[2]))  # [4.72334, 2.6616]


print(F(clustersB[0], paramsB[0], center(clustersB[0]))[1])  # 34
print(F(clustersB[1], paramsB[1], center(clustersB[1]))[1])  # 59
print(F(clustersB[2], paramsB[2], center(clustersB[2]))[1])  # 46

B1, B2 = [1.58001, 3.55172]
print(int(abs(B1) * 10000), int(abs(B2) * 10000))  # 15800 35517
'''


# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [16, 22, 23, 24, 25]
# КЕГЭ = []
# todo на следующем уроке: 27
