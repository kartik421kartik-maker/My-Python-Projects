#.
a=10
while a<=90:
   print(a)
   a+=10

a=50
while a<=92:
   print(a)
   a+=10

#. wap to print the even numbers from 1 to 20 using a while loop ::
p=1
while p<=20:
    if p%2==0:
        print(p)
    p+=1


num = int(input("enter any number"))
temp = num
sum = 0
power = len(str(num))

while temp>0:
   digit = temp %10
   sum+= digit ** power
   temp = temp // 10

if num == sum:
   print(num,"is an armstrong number ")
else:
   print(num, "is not an armstrong number")


#.. WAP TO CHECK PRIME OR NOT::
p=int(input("enter the any no.."))
lim=int(p/2)+1
for i in range(2,lim):
    rem = p%i
    if rem != 0:
            print(p,"is  a prime number:")
            break
else:
   print(p,"is  not a prime")


i=8
while i<56:
   i+=1
   if i==30:
      continue
   print(i)
else:
   print("not satisfy")
#.COUNT THE UPPER AND LOWER CHARECTORS IN THE STRING::
   
s=eval(input("ENTER THE ANY STRING WITH NUMBERS:"))
upper=0
lower=0

for i in s:
   if i.isupper():
      upper+=1
   if i.islower():
      lower+=1
   
print("THE UPPER CASE ARE:",upper)
print("THE LOWER CASE ARE:",lower)
#. WAP TO SUM THE LIST IN THE NUMBERS::

p=[45,556,9,87,87,457,47,477,778,88,778]
sum=0
for i in p:
   sum+=i
print("the sum of the list in numbers:", sum)

#.INPUT A ANY LIST AND PRINT THE MAXIMUM NUMBER IN THE LIST::

p=[45,556,9,87,87,457,47,477,778,88,778]
max_num=p[1]
for i in p:
   if i>max_num:
      max_num=i
print(max_num)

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



   







   
 





 


        
