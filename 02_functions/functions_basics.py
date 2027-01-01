def add_sub(x, y):
    return x + y, x - y

#function is a block where you will have one task to perform and return the result. It can take input parameters and return output values.
result1, result2 = add_sub(9, 1)
print(result1, result2)

def update(x):
    print(id(x))
    x=8
    print(id(x))
    print("x", x)

a = 10
print(id(a))
update(a)
print("a", a)
