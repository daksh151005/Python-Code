# WAP to Find the Intersection of Two Lists
list1 = input("Enter first list (space-separated): ").split()
list2 = input("Enter second list (space-separated): ").split()

intersection = []
seen_in_list2 = []

for item in list1:
    if item in list2 and item not in seen_in_list2:
        intersection.append(item)
        seen_in_list2.append(item)

print("Intersection of the two lists (ordered):")
print(' '.join(intersection))
