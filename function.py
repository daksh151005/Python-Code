"""def add(a,b):
    return a+b
a="dsbd"
b="vedc"
print(add(a,b))
# WAP to demonstrate all the arithmetic opertion using function
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def mod(a,b):
    return a%b
def exp(a,b):
    return a**b
print("Addition:",add(10,20))
print("Subtraction:",sub(10,20))
print("Multiplication:",mul(10,20))
print("Division:",div(10,20))
print("Modulus:",mod(10,20))
print("Exponentiation:",exp(10,20))
 """
# WAP to demonstrate reccursion
"""
def add(a,b):
    def printing():
        print("Addition:",a+b) 
    printing()
    return a+b
a=10
b=20
add(a,b)
"""
'''def fact(n):
    if n == 0:
        return 1
    else:
        result = n * fact(n-1)
    def show():
            print(f"Factorial of {n} is {result}")
    show()
    return result
fact(5)'''
def student(name,age):
    print(f"Name: {name}, Age: {age}")
student("Daksh",19)
