# print the no is the prime or not??::
import math

n=int(input("enter the value of the no of the n::"))
if n <= 1:
    print(False)
else:
    is_prime = True
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            is_prime = False
            break
    print(is_prime)
