
### 5. Floyd's Triangle Pattern
n = 5
num = 1
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(num, end=" ")
        num += 1
    print()


### 6. Pascal's Triangle Pattern
n = 5
for i in range(n):
    print(" " * (n - i - 1), end="")
    for j in range(i + 1):
        print(j + 1, end=" ")
    print()

n=6
for i in range(n):
    print(" " * (n-i-1),end="")
    for j in range(i+1):
        print(j+1, end=" ")
    print()
