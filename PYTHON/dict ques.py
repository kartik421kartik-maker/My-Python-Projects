#.WAP INPUT A NAME OF PLAYERS AND THE COMPETTION WON:
#.1.1 PRINT INTO THE DICT:
#.1.2 PRINT THE MAXIMUM WON PLAYER: WITH COMPETITION WON:

n=eval(input("enter how many students:"))
compwin={}
for i in range(n):
    key=input("enter the name of player:")
    value=int(input("enter the competion won:"))
    compwin[key]=value
print("the dict is:")
print(compwin)


p=max(compwin.values())
print("maximum won",p)
for key,v in compwin.items():
    if p==v:
        print(key)
        break
#. WAP AND DELEAT ROLL NO. OR ITMEM WANT TO WISH:
print("created dictionary:")
m=eval(input("enter the dict:"))
print(m)
rno=input("enter roll no to be deleated?:")
if rno in m:
    del m[rno]
    print("roll no.",rno,"deleated from dict:")
else:
    print("roll no.",rno,"does not exist in dict:")
print("final dict:")
print(m)


N={}
for i in range(10):
    N.setdefault(i)
print("dict is:")
print(N)

s={1:"neha",2:"saima",3:"avnit",4:"ana",5:"shaji"}
while len(s) >=1:
    print("element deleted:",s.popitem())
print("all elements of the dict got deleted in lifo order")
