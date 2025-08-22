# WAP to Find the Largest Number in a List
s = input("Enter numbers separated by space: ").split()
a = []
for x in s:
    a.append(int(x))
m = a[0]
for i in a:
    if i > m:
        m = i
print(m)