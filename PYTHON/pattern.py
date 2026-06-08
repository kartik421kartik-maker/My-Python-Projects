# Easy Level Pattern Questions with Code

### Asterisk Patterns
1. *Right Triangle Pattern*
    - Code:
n = 5
for i in range(1, n + 1):
    for j in range(i):
        print("*", end="")
    print()
```* Example Output:
```
*
**
***
****
*****

2. *Inverted Right Triangle Pattern*
    - Code:
n = 5
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end="")
    print()
```* Example Output:
```
*****
****
***
**
*

3. *Square Pattern*
    - Code:
n = 5
for i in range(n):
    for j in range(n):
        print("*", end="")
    print()
```* Example Output:
```
*****
*****
*****
*****
*****

4. *Hollow Square Pattern*
    - Code:
n = 5
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
```* Example Output:
```
*****
*   *
*   *
*   *
*****

5. *Pyramid Pattern*
    - Code:
n = 5
for i in range(n):
    print(" " * (n - i - 1) + "*" * (2 * i + 1))
```* Example Output:
```
    *
   ***
  *****
 ********
*********

### Number Patterns
1. *Incrementing Number Pattern*
    - Code:
n = 5
num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()
```* Example Output:
```
1
2 3
4 5 6
7 8 9 10
11 12 13 14 15

2. *Decrementing Number Pattern*
    - Code:
n = 5
num = 5
for i in range(n):
    for j in range(i + 1):
        print(num, end=" ")
        num -= 1
    print()
```* Example Output:
```
5
4 3
2 1 0
-1 -2 -3 -4
-5 -6 -7 -8 -9

### Alphabet Patterns
1. *Alphabet Triangle Pattern*
    - Code:
n = 5
char = ord('A')
for i in range(1, n + 1):
    for j in range(i):
        print(chr(char), end=" ")
        char += 1
    print()
```* Example Output:
```
A
B C
D E F
G H I J
K L M N O

2. *Alphabet Pyramid Pattern*
    - Code:
n = 5
char = ord('A')
for i in range(n):
    print(" " * (n - i - 1), end="")
    for j in range(2 * i + 1):
        print(chr(char), end="")
        char += 1
    print()
```* Example Output:
```
    A
   BCD
  EFGHI
 JKLMONP
QRSTUVWXY

#3.

for i in range(7):
    for j in range(5):
        if (i == 0 or i == 3 or i == 6):
            print("*", end=" ")
        elif (i == 1 or i == 2) and j == 0:
            print("*", end=" ")
        elif (i == 4 or i == 5) and j == 4:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
