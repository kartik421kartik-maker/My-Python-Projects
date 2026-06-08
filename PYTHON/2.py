s = "welcome to the python world welcome"
words = s.split()
d = {}
for word in words:
    if word in d:
        d[word] += 1
    else:
        d[word] = 1
print(d)
n=5
num=1
for i in range(1,n+1):
    for j in range(i):
        
        print(num,end="")
        num+=1

    print()
    
