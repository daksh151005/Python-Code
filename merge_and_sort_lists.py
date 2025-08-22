# WAP to Merge Two Lists and Sort it
list1 = input("Enter first set of numbers separated by space: ").split()
list2 = input("Enter second set of numbers separated by space: ").split()
merged_list = []
for num in list1:
    merged_list.append(int(num))
for num in list2:
    merged_list.append(int(num))
merged_list.sort()
print("Merged and sorted list:", merged_list)
