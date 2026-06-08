o=(1,2,3)
i=(1,2,3)
not_in=()
for y in o+i:
    if (y in i and y not in o) or (y in o and y not in i):
        not_in+=(y,)
        
        
else:
    print(not_in)

    
#. Check if a tuple is a subset of another tuple:
t1 = (1, 2)
t2 = (1, 2, 3)
subset = True
for i in t1:
    if i not in t2:
        subset = False
        break
else:
    print("its the subset")
if not subset:
    print("it is not the subset")


#. WAP TO CHECK THE TUPLE HAS DUPLICATE VALUE OR NOT::
t=(456,865,986,89,56,898,68)
for i in t:
    if t.count(i)>1:
        print(i,"contains duplicates elements::")
        break
if i:
    print(i,"contains duplicates elements::")
else:
    print("does not contains duplicate ")

#.Find the symmetric difference of two tuples:
t1 = (1, 2, 3)
t2 = (3, 4, 5)
sym_diff = ()
for i in t1 + t2:
    if (i in t1 and i not in t2) or (i in t2 and i not in t1):
        sym_diff += (i,)
print("Symmetric difference:", sym_diff)

#.Find the intersection of two tuples:
t1 = (1, 2, 3)
t2 = (3, 4, 5)
intersection = ()
for i in t1:
    if i in t2 and i not in intersection:
        intersection += (i,)
print("Intersection:", intersection)


n = 10
fib_tuple = ()
a, b = 0, 1
for _ in range(n):
    fib_tuple += (a,)
    a, b = b, a + b
print(fib_tuple)


n = 10
fib_tuple = (0, 1)
while len(fib_tuple) < n:
    fib_tuple += (fib_tuple[-1] + fib_tuple[-2],)
print(fib_tuple)



t = (1, 2, 3, 4, 5)
try:
    index = t.index(7)
except ValueError:
    index = 2
print(index)




