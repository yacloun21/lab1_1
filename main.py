def evkl(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(evkl(21, 9))
