#WAP to Find the Second Largest Number in a List
s = input("Enter numbers separated by space: ").split()
a = []
for x in s:
    a.append(int(x))

if len(a) < 2:
    print("Need at least 2 numbers")
else:
    largest = second_largest = float('-inf')
    
    for num in a:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num
    
    if second_largest == float('-inf'):
        print("All numbers are equal")
    else:
        print(second_largest)
