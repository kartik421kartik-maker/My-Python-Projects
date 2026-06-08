# loops Functions::

a = ["ritu","kartik","krishita"]
for name in a:
    print(name)
p=[54,5,"kartik",85]
for i in p:
    print(i)
t=[98,79,8987,78,87,545,"hello","python"]
for i in t:
    print(i)
o=(54,554,4545,54)
for i in o:
    print(o)
p="kartik"
for i in p:
    print(i)
p="hello python"
for i in (p):
    print(i)

for i in range(1,10):
    print(i)


a = int(input("enter the value"))

for i in range(1,11):
        print(a*i)
sum=0
for i in range(1,201):
    if i%7==0:
        sum=sum+i
print("the sum of all numbers between 1 to 200 divisible by 7 is",sum)
number = int(input("Enter a number: "))
factorial = 1
for i in range(1, number + 1):
        factorial *= i
print("The factorial of", number, "is", factorial)
lower_limit = 1
upper_limit = 20
sum_evens = 0
sum_odds = 0

for number in range(lower_limit, upper_limit + 1):
    if number % 2 == 0:
        sum_evens += number
    else:
        sum_odds += number

print(f"Range: {lower_limit} to {upper_limit}")
print(f"Sum of even numbers: **{sum_evens}**")
print(f"Sum of odd numbers: **{sum_odds}**")




