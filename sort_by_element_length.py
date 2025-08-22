# WAP to Sort a List According to the Length of the Elements
elems = input("Enter elements separated by space: ").split()
if not elems:
    print("Error: No elements entered")
else:
    pro_elems = []
    for e in elems:
        try:
            pro_elems.append(int(e))
        except ValueError:
            try:
                pro_elems.append(float(e))
            except ValueError:
                pro_elems.append(e)

    sorted_elems = sorted(pro_elems, key=lambda x: len(str(x)))

    print("Elements sorted by length:")
    for e in sorted_elems:
        print(e, end=" ")
    print()
