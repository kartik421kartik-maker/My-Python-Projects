#. WAP TO CHECK THE TUPLE HAS DUPLICATE VALUE OR NOT::
t=(456,56,86,86)
for i in t:
    if t.count(i)>1:
        print(i,"contains duplicates elements::")
        break
else:
    print("dublicates does not exist ")
t = (456, 865, 986, 89, 56, 898, 68,68)

duplicates = []
for i in t:
    if t.count(i) > 1 and i not in duplicates:
        duplicates.append(i)

if duplicates:
    print("Duplicate elements:", duplicates)
else:
    print("Does not contain duplicate elements")
