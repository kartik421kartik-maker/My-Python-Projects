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

