p=(1,22,5)
l=(1,2,58)
inter=()
for i in p+l:
    if i in l and i not in inter:
        inter+=(i,)
print(inter)
