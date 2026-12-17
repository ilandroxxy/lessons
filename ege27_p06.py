# region Домашка: ******************************************************************



# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************



# Максимальное количество идущих подряд символов, среди которых символ T встречается ровно 3 раза
'''
s = 'xxxxxxxTxxxxxxTxxxxTxxxxxTxxTxxxTxxxxxxxxxTxxTxxxxxxxTxxxxxxxx'
# ['xxxxxxx', 'xxxxxx', 'xxxx', 'xxxxx', 'xx', 'xxx', 'xxxxxxxxx', 'xx', 'xxxxxxx', 'xxxxxxxx']
s = s.split('T')
maxi = 0
for i in range(len(s)-3):
    r = 'T'.join(s[i:i+4])
    print(len(r), r)
    maxi = max(maxi, len(r))
    # 25 xxxxxxxTxxxxxxTxxxxTxxxxx
    # 20 xxxxxxTxxxxTxxxxxTxx
    # 17 xxxxTxxxxxTxxTxxx
    # 22 xxxxxTxxTxxxTxxxxxxxxx
    # 19 xxTxxxTxxxxxxxxxTxx
    # 24 xxxTxxxxxxxxxTxxTxxxxxxx
    # 29 xxxxxxxxxTxxTxxxxxxxTxxxxxxxx
print(maxi)
'''

# Максимальное количество идущих подряд символов, среди которых символ T встречается ровно 3 раза
'''
s = 'xxxxxxxTxxxxxxTxxxxTxxxxxTxxTxxxTxxxxxxxxxTxxTxxxxxxxTxxxxxxxx'
s = s.split('T')
maxi = 0
for i in range(len(s)-3):
    r = 'T'.join(s[i:i+4])
    maxi = max(maxi, len(r))
print(maxi)
'''


# № 10105 Демоверсия 2024(Уровень: Средний)
# Текстовый файл состоит из символов T, U, V, W, X, Y и Z.
# Определите в прилагаемом файле максимальное количество идущих подряд символов
# (длину непрерывной подпоследовательности), среди которых символ T встречается ровно 100 раз.
'''
s = open('files/24.txt').readline()
s = s.split('T')
maxi = 0
for i in range(len(s)-100):
    r = 'T'.join(s[i:i+101])
    maxi = max(maxi, len(r))
print(maxi)
'''

# № 9753 Основная волна 19.06.23(Уровень: Сложный)
# Текстовый файл состоит из символов T, U, V, W, X, Y и Z.
# Определите в прилагаемом файле максимальное количество идущих подряд символов
# (длину непрерывной подпоследовательности), среди которых символ Y встречается не более 150 раз.
'''
s = open('files/24.txt').readline()
s = s.split('Y')
maxi = 0
for i in range(len(s)-150):
    r = 'Y'.join(s[i:i+151])
    maxi = max(maxi, len(r))
print(maxi)
'''

# todo: № 25361 ЕГКР 13.12.25(Уровень: Базовый)
# Определите в прилагаемом файле максимальное количество идущих подряд символов,
# среди которых буква F встречается ровно 76 раз, чётная цифра встречается ровно один раз,
# искомая последовательность начинается с этой единственной чётной цифры.
'''
s = open('files/24_25361.txt').readline()
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')

for x in alp[0::2]:
    s = s.replace(x, '*')
s = s.split('F')

maxi = 0
for i in range(len(s)-76):
    r = 'F'.join(s[i:i+77])
    if r.count('*') == 1 and r[0] == '*':
        maxi = max(maxi, len(r))
print(maxi)
'''


# № 20909 Апробация 05.03.25(Уровень: Средний)
# Текстовый файл состоит из заглавных букв латинского алфавита A, B, C, D, E и F.
# Определите в прилагаемом файле максимальное количество идущих подряд символов,
# среди которых пара AB (в указанном порядке) встречается ровно 100 раз.
# Для выполнения этого задания следует написать программу.
'''
s = open('files/24.txt').readline()
s = s.split('AB')
maxi = 0
for i in range(len(s)-100):
    r = 'B' + 'AB'.join(s[i:i+101]) + 'A'
    maxi = max(maxi, len(r))
print(maxi)
'''

# № 17535 Основная волна 07.06.24(Уровень: Средний)
# Текстовый файл состоит из символов A, B, C, D, E и F.
# Определите максимальное количество идущих подряд символов в прилагаемом
# файле, среди которых пара символов CD (в указанном порядке) встречается ровно 160 раз.
'''
s = open('files/24.txt').readline()
s = s.split('CD')
maxi = 0
for i in range(len(s)-160):
    r = 'D' + 'CD'.join(s[i:i+161]) + 'C'
    maxi = max(maxi, len(r))
print(maxi)
'''


# № 19254 ЕГКР 21.12.24(Уровень: Базовый)
# Текстовый файл состоит из символов F, G, Q, R, S и W.
# Определите в прилагаемом файле максимальное количество идущих
# подряд символов, среди которых подстрока FSRQ встречается ровно 80 раз.
'''
s = open('files/24.txt').readline()
s = s.split('FSRQ')
maxi = 0
for i in range(len(s)-80):
    r = 'SRQ' + 'FSRQ'.join(s[i:i+81]) + 'FSR'
    maxi = max(maxi, len(r))
print(maxi)
'''


# № 23762 Демоверсия 2026(Уровень: Средний)
# Текстовый файл состоит из десятичных цифр и заглавных букв латинского алфавита.
# Определите в прилагаемом файле максимальное количество идущих подряд символов,
# среди которых подстрока 2025 встречается не менее 90 раз и при этом
# содержится ровно 80 букв Y.

s = open('files/24.txt').readline()
s = s.split('Y')
maxi = 0
for i in range(len(s)-80):
    r = 'Y'.join(s[i:i+81])
    if r.count('2025') >= 90:
        maxi = max(maxi, len(r))
print(maxi)



# Минимальное количество идущих подряд символов, среди которых символ T встречается ровно 3 раза
'''
s = 'xxxxxxxTxxxxxxTxxxxTxxxxxTxxTxxxTxxxxxxxxxTxxTxxxxxxxTxxxxxxxx'
# ['xxxxxxx', 'xxxxxx', 'xxxx', 'xxxxx', 'xx', 'xxx', 'xxxxxxxxx', 'xx', 'xxxxxxx', 'xxxxxxxx']
s = s.split('T')
mini = 10**8
for i in range(len(s)-1):
    r = 'T' + 'T'.join(s[i:i+2]) + 'T'
    print(len(r), r)
    mini = min(mini, len(r))
print(mini)
'''

# Минимальное количество идущих подряд символов, среди которых символ T встречается ровно 5 раза
'''
s = 'xxxxxxxTxxxxxxTxxxxTxxxxxTxxTxxxTxxxxxxxxxTxxTxxxxxxxTxxxxxxxx'
s = s.split('T')
mini = 10 ** 8
for i in range(len(s) - 3):
    r = 'T' + 'T'.join(s[i:i + 4]) + 'T'
    mini = min(mini, len(r))
print(mini)
'''


# № 27634 Апробация 04.03.26(Уровень: Базовый)
# Текстовый файл состоит из символов T, U, V, W, X, Y и Z.
# Определите в прилагаемом файле минимальное количество идущих подряд
# символов (длину непрерывной подпоследовательности), среди которых символ Z встречается не менее 270 раз.
'''
s = open('files/24.txt').readline()
s = s.split('Z')
mini = 10**8
for i in range(len(s)-268):
    r = 'Z' + 'Z'.join(s[i:i+269]) + 'Z'
    mini = min(mini, len(r))
print(mini)
'''

# № 21717 ЕГКР 19.04.25(Уровень: Средний)


# № 33415 ЕГКР 12.12.26(Уровень: Средний)
# Текстовый файл состоит из заглавных букв латинского алфавита А, В, С, D, E, F, G, H.
# Определите в прилагаемом файле минимальное количество идущих подряд символов,
# среди которых пара букв ВС (в указанном порядке) встречается ровно 3000 раз.
'''
s = open('files/24.txt').readline()
s = s.split('BC')
mini = 10**8
for i in range(len(s)-2998):
    r = 'BC' + 'BC'.join(s[i:i+2999]) + 'BC'
    mini = min(mini, len(r))
print(mini)
'''



# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [1, 2, 8, 9, 10, 15, 16, 17, 19-21, 23, 24.2, 25]
# КЕГЭ = []
# todo на следующем уроке:
