def print_nested(data):
    for item in data:
        if isinstance(item, list):
            print_nested(item)  # Recursive call for nested lists
        else:
            print(item)
my_list = [1, [2, 3], [4, [5, 6]], 7]
print_nested(my_list)


nested_list = eval(input("enter the nested list of numbers:")) 
stack = list(reversed(nested_list))

while stack:
    item = stack.pop()
    if isinstance(item, list):
        stack.extend(reversed(item))
    else:
        print(item)

nested_list = eval(input("enter the nested list of numbers:"))

for item in nested_list:
    if isinstance(item, list):
        for sub_item in item:
            print(sub_item)
    else:
        print(item)
p=eval(input("enter the list:"))
o=len(p)//2

print(p[o])
