s="kartik world python hello"
l=eval(input("enter the letter to count"))
count=0
replace=""
for i in s:
    if i==l:
        count+=1
    elif i=="e":
        replace+="*"
    
    else:
        replace+=i
print(replace)
        
print(count)


Name = ['Astha', 'Rahul', 'Hemant', 'Rama', 'Suhana', 'Ruby']

# Use a list comprehension to check both cases

for n in Name:
    if n[-1]=="a":

        print(n)
x = 1
s = 0
while (x <= 10):
    s = s + x
    x = x + 1
    if (x == 5):
        continue
    print(x)
print(s)

