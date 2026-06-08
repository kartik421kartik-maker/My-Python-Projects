def fibonacci_series(n_terms):
    n1, n2 = 0, 1
    count = 0
    series = []

    if n_terms <= 0:
        return "Please enter a positive integer"
    elif n_terms == 1:
        series.append(n1)
    else:
        while count < n_terms:
            series.append(n1)
            nth = n1 + n2
            n1 = n2
            n2 = nth
            count += 1
    return series

# Example usage:
n = 10
print(f"Fibonacci series up to {n} terms: **{fibonacci_series(n)}**")
numbers = []
for i in range(10):
    
    numbers.append(i + 1) 

total_sum = sum(numbers)
average = total_sum / len(numbers)

print(f"The entered numbers are: {numbers}")
print(f"The sum of the numbers is: **{total_sum}**")
print(f"The average of the numbers is: **{average}**")
