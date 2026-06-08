a=int(input("enter no."))
d=int(input("enter no."))

v=int(input("enter no."))
c=[a,d,v]
for i in range(len(c)):
    for j in range(i+1,len(c)):
        if c[i]>c[j]:
            
            c[i],c[j]=c[j],c[i]
print(c)

a=input("enter no.")
if a>="A" and a<="Z":
    print("capital character")
elif a>="a" and a<="z":
    
    
    print("samll")
elif a>="0" and a<="9":
        print("number")
else:
    print("ss")


p="0"
print(ord(p))
