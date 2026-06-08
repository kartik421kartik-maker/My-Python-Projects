# print the sum of the natural number b\w the 1 to 10:

n=11
sum=5
for n in range (11):
    sum+=n
    print("sum of the",n,"is",sum)
# print the sum of the natural number b\w the 1 to 10:
    
n=10
sum=5
i=1
while i<=n:
    sum+=i
    i+=1
    print("total sum is",sum)
# write a program to find the reverse of the given numbers:
i=int(input("enter the number of the reversing :"))
r=0
while(i>0):
    r=(r*10)+i%10
    i=i//10
print("the value of the reverse number is",r)

j=9
for i in range (1,10,2):
    print(" "*j+i*'*')
    j=j-1
n=int(input("enter the value of the n.as rows"))
for i in range(0,n):
   for j in range(0,n-i-1):
       print(" ",end="")
   for j in range(0,i+1):
       print("* ",end="")
   print()

i="gdaygygosdg"

for ch in i:
    if (ch=='o'):
        print("o found")
        break
        print(ch)
    else:
        print(ch)
    

i="sfhdkfhsidf"
for k in i:
    if (k=='i'):
        print("i found")
        continue
        print(k)
    else:
        print(k)
        
print("loop is ended")
i=1
while i<=10:
    print(5*i)
    i+=1
    
