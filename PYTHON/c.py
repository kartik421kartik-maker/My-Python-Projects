p="kdfkskf"*2
print(type(p))
p="ff"+"dfd"
print(type(p))
p=("ds"+"ads")
print(type(p))
# Key 'c' does not exist, so it sets the default value 3
my_dict = {'b': 2}
value = my_dict.setdefault('c', 3)
print(my_dict)  # {'a': 1, 'b': 2, 'c': 3}
print(value)    # 3
  
# Key 'a' exists, so it returns the existing value 1
value = my_dict.setdefault('a', 10)
print(my_dict)  # {'a': 1, 'b': 2, 'c': 3}
print(value)    # 1

p={454:5745,4874:65,87875:87,485:54}
o=p.setdefault(45,5)
print(p)

c="computer science"

counts=0
countd=0
for i in c:
    if i.isdigit():
        countd+=1
        
    if i.isalpha():
        counts+=1
print(counts)
print(countd)
s=c[0:5]
print(s*4)
    
