#.WAP PRINT THE ALL THE ELELMENTS OF THE NESTED LIST:

p=[25,454,[59,98,659,5]]
for i in p:
    if i>1:
        for j in p[i]:
            print(j)
    else:
        print(p[i])
#.WAP INPUT A NESTED LIST AND PRINT THE ALL THE ELEMENTS USING THE FOR LOOP:
        


nested_list = [1, [2, 3], 4, [5, 6]]

for item in nested_list:
    if isinstance(item, list):
        for sub_item in item:
            
            print(sub_item)
    else:
        print(item)

#.WAP INPUT THE ANY NESTED LIST AND PRINT THE ALL ELEMENTS USING WHILE LOOP:

nested_list = [1, [2, [3, 4]], 5, [6, 7]]
stack = list(reversed(nested_list))

while stack:
    item = stack.pop()
    if isinstance(item, list):
        stack.extend(reversed(item))
    else:
        print(item)
p=[554,5,578,5,7,5]
p.remove(5)
print(p)
del p[3]
print(p)
p=[65656,565,8965,986]
p.pop(565)
print(p)
