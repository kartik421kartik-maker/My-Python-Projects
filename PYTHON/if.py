#. IF FUNCTIONS::

a = 85
if(a>60):
    print(" a is greater than 60")
i=565
if(i==23):
    print(" i is greater than 565")
else:
    print("NO!")

o = 65
if(o>=65):
    print(" o is greater than 65")
t=855
if(t>85):
    print(" t is greater than 85")
r=54
if(r<5):
    print(" r is greater than 5")
else:
    print("NO!")
i= 787
if(i>=787):
    print(" i is greater than 787")

#1. WAP ELIGIBLE FOR VOTE OR NOT!::
age=int(input("ENTER AGE OF THE PERSON:"))
if(age>=18):
    print("ELIGIBLE FOR VOTE::")
else:
    print("NOT ELIGIBLE FOR VOTE::")
#2. WAP FOR POSITIVE NO. OR NEGATIVE::

no=int(input("ENTER THE NO.::"))
if(no>=0):
    print("THE NO. IS POSITVE::")
else:
    print("THE NO IS NEGATIVE::")
#3.WAP TO CHECK NO. IS ODD OR EVEN ::
no=int(input("ENTER THE NO:"))
if(no%2==0):
    print("THE NO. IS EVEN::")
else:
    print("THE NO. IS ODD::")
#4.WAP TO COMPARE THE TWO NO.AND PRINT THE LARGER ONE::
n1=int(input("ENTER THE N1::"))
n2=int(input("ENTER THE N2::"))
if(n1>=n2):
    print("THE N1 IS GREATER THAN N2::")
else:
    print("THE N2 IS GREATER THAN N1::")
#5. WAP IS TO CHECK STRING IS EMPTY OR NOT!::
p=""
if(p==""):
    print("STRING IS EMPTY::")
else:
    print("STRING IS NOT EMPTY::")

#5. WAP THAT ASKS THE USER FOR THRI FAVORITE COLOR ( RED,BLUR,GREEN,YELOW OR PURPLE AND THEN PRINTS OUT A MESSAGE ::
color=input("ENTER THE COLOR NAME::")
if color=="red":
    print("FIRE ENGINE RED!:")
elif(color=="blue"):
    print("OCEAN BLUE!:")
elif(color=="green"):
    print("GRASSY GREEN!:")
elif(color=="yellow"):
    print("SUNSHINE YELLOW!:")
elif(color=="purple"):
    print("ROYAL PURPLE!:")
else:
    print("PLEASE GIVE CORRECT COLOR!")

#.7 WAP THAT ASKS THE USER FOR THEIR AGE AND INCOME. IF THE USER'S AGE IS GREATER THAN 18 AND THEIR  INCOME IS GREATER THAN 50000, PRINT THE CONDITION::
age=int(input("ENTER YOUR AGE::"))
income=int(input("ENTER YOUR INCOME"))
if(age>18 and income>50000):
    print("YOU ARE ELIGIBLE FOR A LOAN.::")
else:
    print("YOU ARE NOT ELIGIBLE FOR A LOAN::")
#.8 WAP TO CALCULATE AND PRINT ROOTS OF A QUADRATIC EQAUTION:
    # ax2+bx+c=0(a!=0)





#.FIND ANY NUMBER WITH INDEXING::
    
a="hello world "
print(a.replace("hello","hii"))
idx=[5,5,15,45,85]
n=int(input("enter the value n:"))
i=1
while i<= len(idx)-1:
    if (idx[i]==n):
        print("found at",i)
    else:
        print("finding ....")
    i+=1
    print(i)


# input monthly sale of employee and give bonus of 10% if sale is more than 50000 otherwise bonus will be 0..


bonus=0
sale=int(input("enter monthlly sales"))
if sale>50000:
    bonus=sale*10/100
print("bonus="+str(bonus))

#. WAP TO ENTER 2 NUMBER AND PRINT THE LARGEST NUMBER:

n1=int(input("enter first number "))
n2=int(input("enter second number "))
lage=n1
if(large<n2):
    large=n2
    n1==n2


else:
    print("both  no. are eqaul:)
print("largest number is",large)
#9.1-program that takes a number and check whaether the given number is odd or even.
num=int(input("enter the integer:"))
if num%2==0:
        print(num,"is even.")
else:
    print(num,"is odd")



