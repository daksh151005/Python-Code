# WAP to Find the Intersection of Two Lists
list1 = input("Enter first list (space-separated): ").split()
list2 = input("Enter second list (space-separated): ").split()

intersection = list(set(list1) & set(list2))

print("Intersection of the two lists:")
print(' '.join(intersection))
