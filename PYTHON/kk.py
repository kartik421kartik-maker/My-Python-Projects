
a = 10
c = 0
for b in range(3, a):
    if b % 3 == 0:
        c = c + b
    else:
        c = c - b
print(a + c)
