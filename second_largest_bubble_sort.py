# WAP to Find the Second Largest Number in a List Using Bubble Sort
numbers = input("Enter numbers separated by space: ").split()
if not numbers:
    print("Error: No numbers entered")
    exit()
try:
    num_list = [int(num) for num in numbers]
except ValueError:
    print("Error: Please enter valid numbers")
    exit()
n = len(num_list)
for i in range(n):
    for j in range(0, n-i-1):
        if num_list[j] > num_list[j+1]:
            num_list[j], num_list[j+1] = num_list[j+1], num_list[j]
if len(num_list) < 2:
    print("Error: Need at least 2 numbers")
elif len(set(num_list)) == 1:
    print("All numbers are equal")
else:
    print("Second largest number:", num_list[-2])
