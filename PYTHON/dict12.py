a={"k":"kartik","h":"hello","p":"python"}
a.get("k")
print(a)
print(a.update({"city":"delhi"}))
print(a.keys())
print(type(a))
r=[644,964,7,47,74,654,98]
print(dict.fromkeys(r,100))

print(a.pop("k"))
print(a.popitem())
r=[644,964,7,47,74,654,98]
r.pop(2)
print(r)
a={"k":"kartik","h":"hello","p":"python"}

p=a.pop("k")
print(p)
print(a.popitem())
a={"k":"kartik","h":"hello","p":"python"}
a.popitem()
print(a)
del a["k"]

print(a)

p=[65,54,4949]
p.sort()
print(p)
my_dict = {65:10, 45: 20, 55: 30}
total_values =sum(my_dict.keys())
print(total_values)
# Result: 60
max

