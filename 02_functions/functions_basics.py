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
#in python everything is an object and variables are references to those objects. When you pass a variable to a function, you are passing the reference to that object. If you change the value of the variable inside the function, it will not affect the original variable outside the function.
a = 10
print(id(a))
update(a)
print("a", a) 

def update_list(lst):
    print(id(lst))
    
    lst[1] = 25
    print(id(lst))
    print("x", lst)

lst = [10, 20, 30]
print(id(lst))
update_list(lst)
print("lst", lst)

def test(lst):
    lst.append(40)
    lst = [50, 60, 70]
    lst.append(80)
    print("Inside:", lst)

numbers = [10, 20, 30]

test(numbers)

print("Outside:", numbers)