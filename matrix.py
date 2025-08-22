import numpy as np
'''
var1 = np.matrix([[1,2,3],[4,5,6]])
var2 = np.matrix([[4,5],[6,7]])
print(var1)
print(var1)
# print(var1-var2)
#print(var1+var2)
#print(var2/var2)
#print("\nElement-wise multiplication (using multiply()):")
#print(np.multiply(var1, var2))
#print("\nElement-wise multiplication (converted to arrays):")
#print(np.array(var1) * np.array(var2))
print("Inverse of Matrix 1")
print(np.invert(var1))
'''
import numpy as np
a = int(input("Enter number of rows of the matrix: "))
b = int(input("Enter number of columns of the matrix: "))
m= []
print("Enter Matrix 1: ")
for i in range(a):
    row = []
    for j in range(b):
        value = int(input(f"Enter element at position ({i+1}, {j+1}): "))
        row.append(value)
    m.append(row)
v1 = np.matrix(m)
print("Enter Matrix 2: ")
m2= []
for i in range(a):
    row = []
    for j in range(b):
        value = int(input(f"Enter element at position ({i+1}, {j+1}): "))
        row.append(value)
    m2.append(row)
v2 = np.matrix(m)
add=np.add(v1,v2)
substract=np.subtract(v1,v2)
multiply=np.multiply(v1,v2)
print("The Addition of Matrix is:")
print(add)
print("The Substraction of Matrix is:")
print(substract)
print("The Multiplication of Matrix is:")
print(multiply)
