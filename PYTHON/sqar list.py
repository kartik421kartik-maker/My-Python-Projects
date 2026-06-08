  
l=[65,5,5,6,46]
sqar=[]
for num in l:
   sqar.append(num**2)
print(sqar)
for o in range(len(l)) :
    print("the sqar of no",l[o],sqar[o])
l=[65,5,5,6,46]
count=0
for i in l:
    if i==5:
        count+=1
        
if count:
   print(count)
else:
   print("not")

        



