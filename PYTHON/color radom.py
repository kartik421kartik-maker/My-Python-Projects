import random
p=1+random.randint(0,2)
c=["blue","pink","green ","red"]
for i in  range(1,p+1):
    for j in range(i+1):
        print(c[j],end="")
    print()

