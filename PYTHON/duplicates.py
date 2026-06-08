#.WAP  TO INPUT TWO TUPLES AND MERGED IT WITH REMOVE DUPLICATES::

t1 = (1, 2, 3)
t2 = (3, 4, 5)
new_t = ()
for i in t1 + t2:
    if i not in new_t:
        new_t += (i,)
print("Merged tuple:", new_t)

t1 = (1, 2, 3)
t2 = ( 4, 5)
common = ()
for i in t1:
    if i in t2 and i not in common:
        common += (i,)
if common:
    
    print("Common elements:", common)
else:
    print("not common")

#. WAP TO PRINT THE DUPLICATES ELEMENTS IN THE TUPLE OR NOT!!:

t = (456, 865, 986, 89, 56, 898 , 68)

duplicates = []
for i in t:
    if t.count(i) > 1 and i not in duplicates:
        duplicates+=[i,]

if duplicates:
    print("Duplicate elements:", duplicates)
else:
    print("Does not contain duplicate elements")

#. WAP TO CHECK IF THE ELEMENTS IN THE FIRST HALF OF A TUPLE ARE SORTED IN ASCENDING ORDER OR NOT:
    
tup=eval(input("ENTER THE TUPLE :"))
In=len(tup)
mid=In//2
if In%2==1:
    mid= mid+1
half=tup[:mid]
if sorted(half)==list(tup[:mid]):
    print("FIRST HALF IF SORTED:")
else:
    print("FIRST HALF IS NOT SORTED:")

#. WAP TO INPUT NAMES OF N STUDENTS AND STORE THEM IN A TUPLE. ALSO, INPUT A NAME  FROM THE USER AND FIND ...

l=[]
n=int(input("HOW MANY STUDENTS ::"))
for i in range(1,n+1):
    name=input("ENTER NAME OF THE STUDENTS"+str(i)+":")
    l.append(name)
ntuple=tuple(l)
nm=input("ENTER NAME TO BE SEARCHED FOR :")
if nm in ntuple:
    print(nm,"EXIST IN THE TUPLE")
else:
    print(nm,"DOES NOT EXIST IN THE TUPLE:")
 


    




    

