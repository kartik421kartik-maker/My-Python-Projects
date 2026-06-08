list1=[21,45,321,43,23,232,3,6]

list2=[322,145,22,23,232,63,6,3]
a = set(list1)
print(a)
intersection=set(list1)& set(list2)
print(intersection)


    
l=[]
while True:
    user_input = input("enter an alphabet to stop:")
    if user_input.isdigit():
        l.append(int(user_input))
    elif user_input.isalpha():
        break
    else:
        print("Invalid input. please enter a number or an alphabet.")
print("numbers entered:", l)


# fibonaci sequence in list:
a,b=0,1
i=1
fib_sequences=[]

while i<=10:
    fib_sequences.append(a)
    print(a)
    a,b=b,a+b
    i+=1


print(fib_sequences)


i = 1
while i <= 10:
    is_prime = True
    j = 2
    while j < i:
        if i % j == 0:
            is_prime = False
            break
        j += 1
    if is_prime and i > 1:
        print(i)
    i += 1
# Output: 2, 3, 5, 7




