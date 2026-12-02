# region Домашка: ******************************************************************


# endregion Домашка: ******************************************************************
# #
# #
# region Урок: ********************************************************************


# Переводы в различные системы счисления
'''
n = 8          # i 012345
print(bin(n))  #  '0b1000'
print(bin(n)[2:])  # '1000'

n = 100_000

print(bin(n)[2:])  # 11000011010100000 - двоичная система счисления
print(f'{n:b}')  # 11000011010100000
print(int('11000011010100000', 2))  # 100000

print(oct(n)[2:])  # 303240 - восмеричная система счисления
print(f'{n:o}')  # 303240
print(int('303240', 8))  # 100000

print(hex(n)[2:])  # 186a0 - 16-ю систему счисления
print(f'{n:x}')  # 186a0
print(int('186a0', 16))  # 100000
# ValueError: int() base must be >= 2 and <= 36, or 0


# 10-я: 0 1 2 3 4 5 6 7 8 9
# 2-я: 0 1
# 8-я: 0 1 2 3 4 5 6 7
# 16-я: 0 1 2 3 4 5 6 7 8 9 A B C D E F

alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
print(alp[:2])  # ['0', '1']
print(alp[:8])  # ['0', '1', '2', '3', '4', '5', '6', '7']
print(alp[:16])  # ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F']
'''


# Универсальная функция перевода в различные системы счисления
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

n = 100_000

print(bin(n)[2:])  # 11000011010100000 - двоичная система счисления
print(convert(n, 2))  # 11000011010100000

print(convert(n, 3))  # 12002011201
print(convert(n, 5))  # 11200000

print(oct(n)[2:])  # 303240 - восмеричная система счисления
print(convert(n, 8))  # 303240

print(hex(n)[2:])  # 186a0 - 16-ю систему счисления
print(convert(n, 16))  # 186A0
'''



#
# № 31502 Демоверсия 2027(Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

RES = []
for n in range(1, 10000):
    # n2 = bin(n)[2:]
    # n2 = f'{n:b}'
    n2 = convert(n, 2)
    if n % 2 == 0:
        n2 = '11' + n2 + '11'
    else:
        n2 = '1' + n2 + '00'
    r = int(n2, 2)
    if r > 95:
        RES.append(r)
print(min(RES))
'''


# № 31351 Пересдача 08.07.26(Уровень: Базовый)
'''
RES = []
for n in range(1, 10000):
    n2 = bin(n)[2:]  # '1010101010'.count('1') -> 5
    if sum(map(int, n2)) % 2 == 0:
        n2 = '10' + n2[2:] + '0'
    else:
        n2 = '11' + n2[2:] + '1'
    r = int(n2, 2)
    if r >= 16:
        RES.append(n)
print(min(RES))
'''



# № 29956 Апробация 14.05.26(Уровень: Базовый)
'''
alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

RES = []
for n in range(1, 10000):
    n3 = convert(n, 3)
    if n % 3 == 0:
        n3 = '1' + n3 + '02'
    else:
        x = (n % 3) * 5
        n3 = n3 + convert(x, 3)
    r = int(n3, 3)
    if r >= 177:
        RES.append(n)
print(min(RES))
'''


# № 28926 ЕГКР 18.04.26(Уровень: Базовый)

alp = sorted('0123456789QWERTYUIOPASDFGHJKLZXCVBNM')
def convert(n, b):
    r = ''
    while n > 0:
        r += alp[n % b]
        n //= b
    return r[::-1]

RES = []
for n in range(1, 10000):
    n3 = convert(n, 3)
    if n % 3 == 0:
        n3 = n3 + n3[-2:]
    else:
        x = sum(map(int, n3)) * 2
        n3 = n3 + convert(x, 3)
    r = int(n3, 3)
    if r > 520 and r % 2 != 0:
        RES.append(r)
print(min(RES))


# i   0    1    2    3
M = ['a', 'b', 'c', 'd']
# -i -4   -3   -2   -1


# endregion Урок: *************************************************************
# #
# #
# ФИПИ = [5, 10, 13, 16, 15, 23, 19-21]
# КЕГЭ = []
# todo на следующем уроке: 14
# Лера и Варвара
