#.WAP TO FORM IN DIFFERENT FORMS::
p=eval(input("ENTER THE ANY STRING AS YOU WISH:"))
O=len(p)
i=0
for a in range(-1,-O-1,-1):
    print(p[i],p[a])
    i+=1
s=input("enter")
print(s[0],".",end="")
for i in range(1,len(s)):
    if s[i]==" ":
        print(s[i+1],".",end=" ")
#.WAP TO REVERSE THE NUMBER:
num = int(input("Enter any number: "))
reversed_num = 0
temp = num

while temp > 0:
    digit = temp % 10 # Extract the last digit
    reversed_num = (reversed_num * 10) + digit # Add the digit to the reversed number
    temp //= 10 # Remove the last digit using integer division

print("The reverse of the number is:",reversed_num)
#. WAP TO COUNT THE NUMBER IS REPEATED HOW MANY TIMES::
number = int(input("Enter a number: "))
digit_to_count = int(input("Enter the digit to count: "))
count = 0
temp = number

while temp > 0:
    digit = temp % 10
    if digit == digit_to_count:
        count += 1
    temp //= 10

print(f"The digit {digit_to_count} appears {count} times in {number}.")
