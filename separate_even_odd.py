  # WAP to Put Even and Odd elements in a List into Two Different Lists
numbers = input("Enter numbers separated by space: ").split()
num_list = []
for num in numbers:
    num_list.append(int(num))

even_numbers = []
odd_numbers = []

for num in num_list:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
