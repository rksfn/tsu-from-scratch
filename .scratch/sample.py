import random

a0b0 = 0
a1b0 = 0
a0b1 = 0
a1b1 = 0

for i in range(100000):
    r = random.random()
    if r > 0.4:
        a = 1
    else:
        a = 0

    r2 = random.random()
    if a == 1:
        if r2 > 2 / 3:
            b = 1
        else:
            b = 0
    else:
        if r2 > 1 / 4:
            b = 1
        else:
            b = 0
    if a == 0 and b == 0:
        a0b0 += 1
    elif a == 0 and b == 1:
        a0b1 += 1
    elif a == 1 and b == 0:
        a1b0 += 1
    else:
        a1b1 += 1

print(a1b1 / (a1b1 + a1b0))

# print(a0b0)
# print(a1b0)
# print(a0b1)
# print(a1b1)
