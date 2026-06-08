s = "Python Programming"
print(s[::2])
str1 = " Welcome to Python! "
print(str1.strip().lower())
s = "He@llo W*orld"
count = 0
for char in s:
    if not char.isalnum() and not char.isspace():
        count += 1
print(count)
p="jk"
print(p.isalnum())
print(p.isspace())
s1 = "Programming"
s2 = "Python"
print(s1[:4] + s2[-2:])

p="hj"
o="hj"
if p==o:
    print("yes")
s1=eval(input("enter the string1:"))
s2=eval(input("enter the string2:"))
if len(s1)!=len(s2):
    print("not annagrams strings:")
else:
    if sorted(s1)==sorted(s2):
        print("annagrams")
    else:
        print("no annagrams:")
# palindromme or not:
s=eval(input("enter the string1:"))
if(s==s[::-1]):
    print(s,"palindrome")
else:
    print("not palindrome:")
#. VOWELS:
s1=eval(input("enter the string1:"))
count=0
for i in s1:
    if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
        print(count)
        count+=1
        
    
s1=eval(input("enter the string1:"))
vowels=["a","e","i","o","u"]
count=0
for a in s1:
    if a in vowels:
        count+=1
print("the totals are ",count)

p=eval(input("ENTER THE ANY STRING AS YOU WISH:"))
for i in p:
       print(i,"-",end=" ")

    
