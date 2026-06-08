#.1 WAP INPUT A LIST AND CALCULATE THE SQAR: OF NUMBERS IN LIST::
l=eval(input("ENTER THE ANY LIST OF THE NUMBERS:"))
for t in l:
    print("the sqare of the numbers in l::",t,"is",t**2)

    
#.2 WAP INPUT A LIST AND CALCULATE THE SQAR: OF NUMBERS IN LIST::ACC. TO THE INDEXING::    
numbers=eval(input("ENTER THE ANY LIST OF THE NUMBERS:"))
index=numbers[int(input("ENTER ANY INDEXING NO:"))]
print("THE NUMBER IS:", index,"AND SQAR IS::",index**2)


#.3 WAP TO CONVERT LIST IN ASCENDING ORDER::
p=eval(input("ENTER THE ANY LIST OF THE NUMBERS:"))
print("THE ORIGINAL LIST IS:",p)
for i in range(len(p)):
    for j in range(i+1,len(p)):
        if p[i] > p[j]:
            p[i],p[j]=p[j], p[i]            
print("IN THE ASCENDING IS:",p)


#. SQAR THE NUMBERS IN THE LIST::
  
l=[65,5,5,6,46]
sqar=[]
for num in l:
   sqar.append(num**2)
print(sqar)
for o in range(len(l)):
    print("the sqar of no",l[o],sqar[o])

#.COUNT THE NUMBER HOW MANY TIMES IT IS PRESENT IN THE LIST::
 
l=[65,5,5,6,46]

print(l)
n=int(input("enter the number want to count::"))
count=0
for i in l:
    if i==n:
        count+=1
print(count)


#.WAP TO FIND THE SECOND LARGEST NUMBER OF  LIST OF NUMBERS:

l=eval(input("enter the any list::"))
length=len(l)
biggest=secondbiggest=l[0]
for i in range(1,length):
    if l[i]>biggest:
        secondbiggest=biggest
        biggest =l[i]
    elif l[i]>secondbiggest:
        secondbiggest=l[i]
print("largest number of list:",biggest)
print("second largest number is::",secondbiggest)

l=eval(input("enter the list::"))
length=len(l)
element=int(input("enter a element::"))
count=0
for i in range(0,length):
    if element==l[i]:
       
        count+=1
if count==0:
    print(element,"not found in given list::")
else:
    print(element,"has frequency as ",count,"in given list::")
    
    
       
















