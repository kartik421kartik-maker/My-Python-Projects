temp_list = ()

print("Enter elements (Type 'A' to stop):")

while True:
    element = input("Enter element: ")
    
    
    if element.isspace():
        break
        
    temp_list+=(element,)

print("\nFinal Tuple:")
print( temp_list)


n = int(input("Enter the number of terms: "))
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

o=int(input("enter the number:"))
l=int(input("enter the number:"))
if o>l:
    smaller=l
else:
    smaller=o
for i in range(1, smaller+1):
    if(o%i==0)and l%i==0:
        hcf=i 
lcm=(o*l)/hcf
print("hcf is",hcf)
print("lcm is",lcm)



s=int(input("enter the number:"))
su=0

while s!=0:
    digit=s%10
    s=s//10
    su+=digit
print(su)
