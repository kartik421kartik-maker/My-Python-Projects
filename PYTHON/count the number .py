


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



# Define the list of integers
numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

# Initialize variables to store the maximum sum and the current sum
max_sum = float('-inf')
current_sum = 0

# Iterate over the list to find the maximum sum
for num in numbers:
    current_sum += num
    max_sum = max(max_sum, current_sum)
    current_sum = max(0, current_sum)

# Print the maximum sum
print("Maximum Sum of Subarray:", max_sum)



    
    
       

