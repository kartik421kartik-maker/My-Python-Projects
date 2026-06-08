




x=int(input("enter the limit:"))
for num in range(x+1):
    i=2
    while i<num:
        if num%2==0:
            print(num,"nahh")
            break

        i=i+1
        
    else:
        print(num,"is a prime number:")



i=1
s=0
while True:
    num=int(input("enter the number:"))
    while i<num:
        if num%i==0:
            s+=i
        i=i+1
    if s==num:
        print("it is a perfect no.")
    else:
        print("it is not perfect  no.")
    p=input("enter the any alphabet to stop or enter to continue:")
    
    if p.isalpha():
        break



limit = int(input("Enter a limit: "))
print("Perfect numbers up to", limit, "are:")

for num in range(1, limit + 1):
    sum_divisors = sum(i for i in range(1, num) if num % i == 0)
    if sum_divisors == num:
        print(num,"it is perfect number:")



x=float(input("enter value of x:"))
y=int(input("enter the limit:"))
s=0
for i in range(0,y+1):
    fact=1
    for k in range(1,i+1):
        fact=fact*k
    s+=(-x**i)/fact
print(s)


t=tuple()
n=int(input("enter the any number:"))
for i in range(n):
    a=input("enter number:")
    t=t+(a,)
print("output is:")
print()

