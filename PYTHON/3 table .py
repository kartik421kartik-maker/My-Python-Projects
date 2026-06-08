idx=[5,5,15,45,85]
n=int(input("enter the value n:"))
i=1
while i<= len(idx)-1:
    if (idx[i]==n):
        print("found at",i)
    else:
        print("finding ....")
    i+=1
    print(i)

