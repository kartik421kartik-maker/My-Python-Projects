l=[1,3,5,7,8]
finallist=[l[0]]
for i in range (1,len(l)):
    finallist +=[finallist[i-1]+l[i]]
print(finallist)

l=eval(input("enter the list:"))
sum=0
x=len(l)
for i in range(0,x):
    if type(l[i])==int:
        if l[i]%10==3:
            sum+=l[i]
print(sum)
n=[46,5499,6479,649,49,46579,56]
l=len(n)
i=0
while i<l-1:
    if n[i]%7==0:
        n[i], n[i+1]=n[i+1],n[i]
        i=i+2
    else:
        i=i+1
print(n)
    

cxi=dict()
n=int(input("enter the total number of section in xi class:"))
i=1
while i<=n:
    a=input("enter  section:")
    b=input("enter the stream  name:")
    cxi[a]=b
    i=i+1
print("class",'\t','section','\t',"stream name:")
for i in cxi:
    print("xi",'\t',i,'\t',cxi[i])
