# region Домашка: ******************************************************************


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


'''
print('1 2 3 4 5 6 7 8')
from itertools import permutations
table = '15 16 17 23 28 32 34 38 43 46 47 51 56 58 61 64 65 71 74 82 83 85'
graph = 'AD DA AE EA AH HA HE EH HC CH EB BE CB BC BF FB FD DF FG GF GD DG'
for p in permutations('ABCDEFGH'):
    new_table = table
    for i in range(1, 8+1):
        new_table = new_table.replace(str(i), p[i-1])
    if sorted(graph.split()) == sorted(new_table.split()):
        print(*p)
'''
# 1 2 3 4 5 6 7 8
# H G F B A E C D




# s1 = 'AD DA AE EA AH HA HE EH HC CH EB BE CB BC BF FB FD DF FG GF GD DG'
# s2 = 'DA AD AE EA AH HA HE EH HC CH EB BE CB BC BF FB FD DF FG GF GD DG'

# print('AD DA AE EA AH HA HE EH HC CH EB BE CB BC BF FB FD DF FG GF GD DG'.split())
#


# i    0    1    2    3    4    5    6    7
# i+1  1    2    3    4    5    6    7    8
#    ('H', 'G', 'F', 'E', 'D', 'C', 'B', 'A')

# new_table = 15 16 17 23 28 32 34 38 43 46 47 51 56 58 61 64 65 71 74 82 83 85
# new_table = H5 H6 H7 23 28 32 34 38 43 46 47 5H 56 58 6H 64 65 7H 74 82 83 85
# new_table = H5 H6 H7 G3 G8 3G 34 38 43 46 47 5H 56 58 6H 64 65 7H 74 8G 83 85
# new_table = H5 H6 H7 GF G8 FG 34 F8 43 46 47 5H 56 58 6H 64 65 7H 74 8G 8F 85
# new_table = H5 H6 H7 GF G8 FG 3E F8 E3 E6 E7 5H 56 58 6H 64 65 7H 7E 8G 8F 85
# new_table = HD H6 H7 GF G8 FG 3E F8 E3 E6 E7 DH D6 58 6H 64 6D 7H 7E 8G 8F 8D
# new_table = HD H6 H7 GF G8 FG 3E F8 E3 E6 E7 DH D6 58 6H 64 6D 7H 7E 8G 8F 8D

# new_table == graph


# № 31209 Резерв 22.06.26(Уровень: Базовый)
'''
print('1 2 3 4 5 6 7')
from itertools import permutations
table = '13 16 17 23 24 26 31 32 34 42 43 47 56 57 61 62 65 71 74 75'
graph = 'AF FA AC CA AD DA DG GD DE ED GC CG GE EG EB BE CB BC BF FB'
for p in permutations('ABCDEFG'):
    new_table = table
    for i in range(1, 7+1):
        new_table = new_table.replace(str(i), p[i-1])
    if sorted(graph.split()) == sorted(new_table.split()):
        print(*p)
'''
# 1 2 3 4 5 6 7
# C D G E F A B
'# C E G D F B A'


# № 31139 Основная волна 19.06.26(Уровень: Базовый)
'''
print('1 2 3 4 5 6 7')
from itertools import permutations
table = '14 17 23 25 32 34 36 41 43 46 52 56 57 63 64 65 71 75'
graph = 'AC CA CF FC FA AF AE EA EB BE BG GB GC CG GD DG DF FD'
for p in permutations('ABCDEFG'):
    new_table = table
    for i in range(1, 7 + 1):
        new_table = new_table.replace(str(i), p[i - 1])
    if sorted(graph.split()) == sorted(new_table.split()):
        print(*p)
'''


# № 31108 Основная волна 18.06.26(Уровень: Базовый)

print('1 2 3 4 5 6 7 8')
from itertools import permutations
table = '12 15 18 21 27 35 36 46 48 51 53 58 63 64 67 72 76 81 84 85'
graph = 'AC CA AG GA AD DA GE EG EF FE FH HF DH HD HB BH BC CB GC CG'
for p in permutations('ABCDEFGH'):
    new_table = table
    for i in range(1,8+1):
        new_table = new_table.replace(str(i),p[i -1])
    if sorted(graph.split()) == sorted(new_table.split()):
       print(*p)

# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [1, 2, 5, 13, 14, 15, 16, 23, 19-21, 25]
# КЕГЭ = []
# todo на следующем уроке: 8, 9, 17, 24
# Степан и Дамир
