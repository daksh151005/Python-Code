# WAP to Find the Union of two Lists
list1 = input("Enter first list (space-separated): ").split()
list2 = input("Enter second list (space-separated): ").split()

union = list(set(list1 + list2))

print("Union of the two lists:")
print(' '.join(union))
