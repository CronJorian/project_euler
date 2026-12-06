x = 1


def check(x):
    x2 = sorted(str(x * 2))
    x3 = sorted(str(x * 3))
    x4 = sorted(str(x * 4))
    x5 = sorted(str(x * 5))
    x6 = sorted(str(x * 6))
    x = sorted(str(x))
    for i in range(len(x)):
        if not (x[i] == x2[i] == x3[i] == x4[i] == x5[i] == x6[i]):
            return False
    return True


x = 1
found = False
while not found:
    if check(x):
        print(x)
        found = True
    x += 1
