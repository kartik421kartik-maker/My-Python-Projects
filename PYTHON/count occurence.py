l=eval(input("enter the list::"))
length=len(l)
element=int(input("enter a element::"))
count=0
for i in range(0,length):
    if element==l[i]:
       
        count+=1
if count==0:
    print(element,"not found in given list::")
else:
    print(element,"has frequency as ",count,"in given list::")
    
    
           1

# Define the list and the number of positions to rotate
my_list = [1, 2, 3, 4, 5]
positions = 2

# Calculate the actual number of positions to rotate
positions = positions % len(my_list)

# Rotate the list to the right
rotated_list = my_list[-positions:] + my_list[:-positions]
 
# Print the original and rotated lists
print("Original List:", my_list)
print("Rotated List:", rotated_list)



p="kartik"
o=p[: :-1]
print(o)

# Define the list of integers
numbers = [-2, 1, -3]
p=len(numbers)
print("the elements in numbers",p,"the subsets of the numbers are:",2**p)

 
# Initialize variables to store the maximum sum and the current sum
max_sum = float('-inf')

 
current_sum = 0


for num in numbers:
    current_sum += num
    max_sum = max(max_sum, current_sum)
    current_sum = max(0, current_sum)
print("Maximum Sum of Subarray:", max_sum)










