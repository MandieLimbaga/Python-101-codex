

def hypotenuse(a, b):
 c = (a**2 + b**2) ** 0.5
 return c

a = input('Enter value for A:')
b = input('Enter value for B:')
a = int(a)
b = int(b)

print(hypotenuse(a, b))

