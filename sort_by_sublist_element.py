# WAP to Sort the List According to the Second Element in Sublist
print("Enter sublists (each sublist should have at least 2 elements)")
print("Enter 'd' when finished")

sublists = []
while True:
    user_input = input("Enter space-separated elements of sublist: ")
    if user_input.lower() == 'd':
        break
    elements = user_input.split()
    if len(elements) < 2:
        print("Error: Each sublist must have at least 2 elements")
        continue
    sublists.append([int(x) for x in elements])
sublists.sort(key=lambda x: x[1])

print("Sorted list by second element:")
for sublist in sublists:
    print(sublist)
