#...


person = {"John": 30, "Alice": 25, "Bob": 40}
max_age = 0
max_name = ""
for name, age in person.items():
    if age > max_age:
        max_age = age
        max_name = name
print(max_name, max_age)
#..
person = {"John": 30, "Alice": 25, "Bob": 40}
min_age = float('inf')
min_name = ""
for name, age in person.items():
    if age < min_age:
        min_age = age
        min_name = name
print(min_name, min_age)
#

person = {"John": 30, "Alice": 25, "Bob": 40}
total_age = 0
count = 0
for age in person.values():
    total_age += age
    count += 1
average_age = total_age / count
print(average_age)
#..

person = {"John": 30, "Alice": 25, "Bob": 30}
age = 30
names = []
for name, person_age in person.items():
    if person_age == age:
        names.append(name)
print(names)
#..

person1 = {"John": 30, "Alice": 25}
person2 = {"Bob": 40, "Charlie": 35}
merged_person = {}
for name, age in person1.items():
    merged_person[name] = age
for name, age in person2.items():
    merged_person[name] = age
print(merged_person)
#..



a=[21,8,15,27,2,80,5]
print("original list is",a)
n=len(a)
for i in range(1,n):
    key = a[i]
    i=i-1
    while i>=0 and a[i]>key:
        a[i+1]=a[i]
        i=i-1
        a[i+1]=key
        print("after pass",i,":",a)
print("sorted list is",a)



import math
print(math.cos(90))




#..3. Calculate the volume of a sphere with radius 4 using math.pi and math.pow().
import math
radius = 4
volume = (4/3) * math.pi * math.pow(radius, 3)
print(volume)
# Output: 268.082573106329
#...4. Calculate the distance between two points (1, 2) and (4, 6) using math.sqrt() and math.pow().
import math
x1, y1 = 1, 2
x2, y2 = 4, 6
distance = math.sqrt(math.pow(x2-x1, 2) + math.pow(y2-y1, 2))
print(distance)
# Output: 5.0
#...5. Calculate the angle between two vectors (1, 2) and (3, 4) using math.atan2().
import math
x1, y1 = 1, 2
x2, y2 = 3, 4
dot_product = x1*x2 + y1*y2
magnitude1 = math.sqrt(math.pow(x1, 2) + math.pow(y1, 2))
magnitude2 = math.sqrt(math.pow(x2, 2) + math.pow(y2, 2))
angle = math.acos(dot_product / (magnitude1 * magnitude2))
print(math.degrees(angle))
# Output: 10.304846468766044











