a= (7,8,5,96,3,14,52,8,96,32,10,87)
i=(665,895,65,957)
print(a)
print(type(a))
print(len(a))
print(a.count(8))
print(max(a))
print(min(a))
print(a*4)
print(sum(a))

print(a[5])
print(a+i)



p=(5455,66,98,5497,79,5796,56)
t=(45,45,45,47,689,495,9)
o=(6656,895,88578,568,9)
print(p)
print(len(p))
print(t+o+p)
print(p.count(56566))
print(max(p))
print(sorted(p))
o=[564,54,445878,457887,7,577,870]
print(sorted(o))
o.sort()
print(o)
print(min(o))



p=("a","e","i","y","l")
for i in p:
    print(i)
    


o=("helo python")
for i in o:
    print(i)


o=(45,45,5,2,8,65,5,86,"kartik","hello",66,5,4)

p=o[2:5]*2
print(p)

#.1.1convert the Tuple in Descending order::

tup = (1, 5, 3, 2, 4)
lst = list(tup)
lst.sort(reverse=True)
tup_descending = tuple(lst)
print("Original Tuple:", tup)
print("Tuple in Descending Order:", tup_descending)

#.1.2

p=eval(input("enter the tuple"))
print(sorted(p,reverse=True))
#. WAP  to check tuple is in descending order or not::

a = (1,8,6,3,2,59,12)
if sorted(a,reverse=True)==a:
    print("tuple is sorted  in descending order")
else:
    print("tuple is not sorted in descending order")

#. WAP TO FIND THE MIDDLE POSITION OF  THE TUPLE:
tup = (1, 2, 3,"kartik","python",4, 5)
length = len(tup)
middle_index = length // 2
if length % 2 == 0:
    print("Tuple has an even number of elements. So could not find the middle position::")
else:
    print("The middle element is:", tup[middle_index])

#. WAP TO CHECK THE TUPLE HAS DUPLICATE VALUE OR NOT::
t=(456,865,986,89,89,56,898,68,456)
for i in t:
    if t.count(i)>1:
        print(i,"contains duplicates elements::")
        break
    else:
        print("does not contains duplicate ")
t = (456, 865, 986, 89, 56, 898, 68)

duplicates = []
for i in t:
    if t.count(i) > 1 and i not in duplicates:
        duplicates.append(i)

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





t1 = (1, 2, 3)
t2 = (3, 4, 5)
new_t = ()
for i in t1 + t2:
    if i not in new_t:
        new_t += (i,)
print("Merged tuple:", new_t)/




    





