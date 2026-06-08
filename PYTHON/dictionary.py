p={"k":"kartik","h":"hello","p":"python"}
print(p)
print(type(p))
o=p.keys()
print(type(o))
print(p.values())

print(len(p))
i=p.items()
print(type(i))


p=[[2,"helo"],["kartik"]]
print(p[0][1])
print(type(p))
t=(("kartik"),1,(1,9,89))
print(t[2][1])

a={"k":"kartik","h":"hello","p":"python"}
print(a.get("k"))
a.update({"city":"delhi"})
print(a)
a.pop("k")
print(a)
a.popitem()
print(a)
del a['p']
print(a)
p={1:"kartik",2:"hello",3:"pyhton",4:"56"}
print(p)
r=[644,964,7,47,74,654,98]
p=dict.fromkeys(r,100)
print(p)
p.clear()
print(p)
p={"k":65,"t":45,"u":789,"a":886}
o=sorted(p,reverse=True)
print(o)
o=sorted(p,reverse=False)
print(o)
o.copy()
print(o)
my_dict = {'b': 2}

# Key 'c' does not exist, so it sets the default value 3
value = my_dict.setdefault('c', 3)
print(my_dict)  # {'a': 1, 'b': 2, 'c': 3}
print(value)    # 3
  
# Key 'a' exists, so it returns the existing value 1
value = my_dict.setdefault('a', 10)
print(my_dict)  # {'a': 1, 'b': 2, 'c': 3}
print(value)    #





