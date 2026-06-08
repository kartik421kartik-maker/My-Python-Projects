p="kartik is a good student:"
print(p.index("kart"))
print(p.find("karp"))
print("#".join(p))

print(p.split("t"))
print(p.partition(" a"))
#.. COUNT EVEN AND ODD NO. FROM THE GIVEN LIST::
l=[1,2,9,6,6,585,68,5,6,58,5,55,8]
print(l)
counte=0
counto=0
for i in l:
    if i%2==0:
        counte+=1
    else:
        counto+=1
print(counte)
print(counto)
#.TRAVERSING IN STRING::
p=eval(input("ENTER THE ANY STRING AS YOU WISH:"))
for i in p:
       print(i,"-",end="")
#. WAP INPUT AN ANY STRING AND OUTPUT IN REVERSE IN ORDER::
P=eval(input("ENTER THE ANY STRING AS YOU WISH:"))

print("THE",P,"IN REVERSE ORDER:")
l=len(p)
for i in range(-1,-l-1,-1):
    print(p[i])
#.WAP TO FORM IN DIFFERENT FORMS::
p=eval(input("ENTER THE ANY STRING AS YOU WISH:"))
l=len(p)
i=0
for a in range(-1,-l-1,-1):
    print(p[i],p[a])
    i+=1
s=input("enter")
print(s[0],".",end='')
for i in range(1,len(s)):
    if s[i]=='':
        print(s[i+1],".",end="")



