s="kartik"
r=""
for i in s:
    if i not in r:
        r+=i
print(r)
        
i="kartik"
vowels="aeiou"
r=""
for c in i:
    if c in vowels:
        r+="*"
    else:
        r+=c
print(r)    

r="kartik world python"
s=r.split()
longest=max(s,key=len)
print(longest)
l=[8,8,5,65,68,9885,49]
s=sorted(l,reverse=True)
print(s[1])


t=(2,8,2,8,6,789,8)
n=eval(input("enter the number want to check"))
if n==i:
    print("yes")
else:
    print("no")


t=[1,3,5,8]
a,b,c,d=t
print(a)
print(b)
print(c)
print(d)
