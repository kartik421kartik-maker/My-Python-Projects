   # print hello 2 times:
i=1
while i<=2:
    print("hello",i)
    i+=1
# print countings from 1 to 10:
i=1
while i<=10:
    print(i)
    i+=1
# print countings reverse order from 10 to :
i=10
while i>=1:
    print(i)
    i-=1
# print the multiplication table of no n:
n=int(input("enter the no of the table :"))
i = 1
while i <= 10:
    print(n*i)
    i+=1
# table of 65:
i=1
while i<=10:
    print(65*i)
    i+=1
# find the no in the list :
nums = [ 1,4,9,16,25,36,49,64,81,100]
x= int(input("enter the value of the variable of x:"))
i =0
while i<= len(nums)-1:

    if (nums[i]==x):
            print("found at ",i)
    else:
        print("finding",i)
    i+=1


# facctorial of the random no using while loop..
n=int(input("enter the value of the no n:"))
fact = 1
i=1
while i<=n:
    fact*=i
    i+=1
print("the factorial of n is ",fact)
# facctorial of the random no using for loop..
n=int(input("enter the value of the no n:"))
fact=1
for i in range (1,n+1):
    fact*=i
print("the value of the no n factorial is ", fact)
# print the sum of the natural number b\w the 1 to 10:
sum=0
for n in range (10):
    sum+=n
    print("sum of the",n,"is",sum)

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

/    


