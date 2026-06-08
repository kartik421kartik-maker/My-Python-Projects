i="hello"

for ch in i:
    if (ch=='o'):
        print("o found")
        break
        print(ch)
    else:
        print(ch)
    

i="kartik"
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
i=1
while i<=10:
    print(i)
    if (i==5):
        break
    i+=1
   
i=0
while i<=5:
    if(i==3):
         i+=1
         continue
    print(i)
    i+=1

list=[5,5,5,345]
for el in list:
    print(el)
