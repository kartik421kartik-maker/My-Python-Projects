# SWAP THE VARIABLES:

a=int(input("enter the value:"))
b=int(input("enter the value:"))
c=int(input("enter the value:"))
a,b,c=a,a+b,a+b+c
print(a,"\n",b,"\n",c,"\n")

#. REVRESE THE SENTENCE WORDS:

s="welcome to python world"
o=s.split()
rev=[]
for w in o:
    rev.append(w[::-1])
print("".join(rev))

p=["kartik","kart"]
print(" ".join(p))

s=eval(input("enter the string:"))
vowels="aeiouAEIOU"
count=0
u=0
l=0
d=0

for i in s:
    if i in vowels:
        count+=1
    elif i.isupper():
        u+=1
    elif i.islower():
        l+=1
    elif i.isdigit():
        d+=1
print(u)
print(l)
print(d)
print(count)
if s==s[::-1]:
    print("string is pallindrome:")
else:
    print("string is not pallindrome:")
