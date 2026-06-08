s={1:"neha",2:"saima",3:"avnit",4:"ana",5:"shaji"}
while len(s) >=1:
    print("element deleted:",s.popitem())
print("all elements of the dict got deleted in lifo order")
print(s)


d={"john":50000,"kartik":80000,"rahul":600000,"pr":5000000}
for d, salary in d.items():
    if salary>50000:
        print(d)

d={"5":50000,"1":80000,"2":600000,"3":5000000}

ds={product:d*0.9 for product,d in d.items()}
print(ds)
