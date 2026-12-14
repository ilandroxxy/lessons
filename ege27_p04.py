# region Домашка: ******************************************************************


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# № 23378 Резервный день 19.06.25(Уровень: Базовый)
# 1 куча: s-3, s-6, s/3 до меньшего | s <= 27 | s >= 28
'''
from math import ceil, floor
def F(s, n):
    if s <= 27:
        return n % 2 == 0
    if n == 0:
        return 0
    h = [F(s - 3, n-1),  F(s - 6, n-1),  F(floor(s / 3), n-1)]
    return any(h) if (n - 1) % 2 == 0 else all(h)
    return any(h) if (n - 1) % 2 == 0 else any(h)


print(19, [s for s in range(28, 1000) if F(s, n=2)])
print(20, [s for s in range(28, 1000) if F(s, n=3) and not F(s, n=1)])
print(21, [s for s in range(28, 1000) if F(s, n=4) and not F(s, n=2)])
'''


# № 23278 Основная волна 11.06.25(Уровень: Базовый)
# 1 куча: s-3, s-8, s/3 до меньшего | s <= 16 | s > 17
'''
from math import ceil, floor
def F(s, n):
    if s <= 16:
        return n % 2 == 0
    if n == 0:
        return 0
    h = [F(s - 3, n-1),  F(s - 8, n-1),  F(floor(s / 3), n-1)]
    return any(h) if (n - 1) % 2 == 0 else all(h)
    return any(h) if (n - 1) % 2 == 0 else any(h)


print(19, [s for s in range(17, 1000) if F(s, n=2)])
print(20, [s for s in range(17, 1000) if F(s, n=3) and not F(s, n=1)])
print(21, [s for s in range(17, 1000) if F(s, n=4) and not F(s, n=2)])
'''

# № 33412 ЕГКР 12.12.26(Уровень: Базовый)
# 2 кучи: a-4, s-4, a/3, s/3 до меньшего | a+s <= 35 | a=13 | s > 23

from math import ceil, floor
def F(a, s, n):
    if a + s <= 35:
        return n % 2 == 0
    if n == 0:
        return 0
    h = [F(a-4, s, n-1), F(a, s-4, n-1), F(floor(a/3), s, n-1), F(a, floor(s/3), n-1)]
    # return any(h) if (n - 1) % 2 == 0 else all(h)
    return any(h) if (n - 1) % 2 == 0 else any(h)


print(19, [s for s in range(24, 1000) if F(13, s, n=2)])
print(20, [s for s in range(24, 1000) if F(13, s, n=3) and not F(13, s, n=1)])
print(21, [s for s in range(24, 1000) if F(13, s, n=4) and not F(13, s, n=2)])


# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [16, 18, 23, 19-21]
# КЕГЭ = []
# todo на следующем уроке:
