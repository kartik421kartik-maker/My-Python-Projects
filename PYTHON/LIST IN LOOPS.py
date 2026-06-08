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

