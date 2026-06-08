i=5
fact=1
a=1
while a<=5:
    fact*=a
    a+=1

print(fact)

sum_even=0
sum_odd=0


for i in range(0,5+1):
    if i%2==0:
        sum_even+=i
    else:
        sum_odd+=i
print(sum_even)
print(sum_odd)



n=int(input("enter the number;"))
lim =int((n/2)+1)
for i in range(2,lim):
    if i%2==0: 
        print("it is not prime number:")
        break
    else:
        print("prime number")


        
limit = int(input("Enter a limit: "))
print("Prime numbers up to", limit, "are:")
for num in range(2, limit + 1):
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            break
    else:
        print(num,"\n")
