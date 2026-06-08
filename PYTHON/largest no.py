


numbers = [10, 20, 30, 40, 50]

if len(numbers) < 2:
    print("No second largest element exists")
else:
    max_num = second_max = float('-inf')
    for num in numbers:
        if num > max_num:
            second_max = max_num
            max_num = num
        elif num > second_max and num != max_num:
            second_max = num

    if second_max == float('-inf'):
        print("No second largest element exists")
    else:
        print("The second largest element is:", second_max)
