#.Find the symmetric difference of two tuples:
t1 = (1, 2, 3)
t2 = (3, 4, 5)
sym_diff = ()
for i in t1 + t2:
    if (i in t1 and i not in t2) or (i in t2 and i not in t1):
        sym_diff += (i,)
print("Symmetric difference:", sym_diff)


#.Find the union of two tuples:

t1 = (1, 2, 3)
t2 = (3, 4, 5)
union = ()
for i in t1 + t2:
    if i not in union:
        union += (i,)
print("Union:", union)
#.Check if two tuples are identical:

t1 = (1, 2, 3)
t2 = (1, 2, 3)
identical = True
if len(t1) != len(t2):
    identical = False
else:
    for i in range(len(t1)):
        if t1[i] != t2[i]:
            identical = False
            break
if identical:
    print("the tuples are identical:")
else:
    print("Are t1 and t2  are not identical? ")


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

t=(1,)*3
p=list(t)
p[0]=2
print(p)

t=('mega')*3
print(type(t))

