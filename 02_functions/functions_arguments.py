def add(a, b): #accepting two arguments in the function & a abd b are formal arguments
    c = a + b
    print(c)

add(5, 10) #passing two arguments to the function & 5 and 10 are actual arguments 

# types of actual arguments:
# 1. Positional arguments
# 2. Keyword arguments
# 3. Default arguments
# 4. Variable-length arguments

# Positional arguments
def student(name,age):
    print(name)
    print(age)

student("mohit", 23)

# Keyword arguments
def student(name, age):
    print(name)
    print(age-5)

student(age=23, name="mohit")

# Default arguments
def student(name, age=18):
    print(name)
    print(age)

student("mohit")

# Variable-length arguments
def sum(a, *b):
    c = a
    for i in b:
        c += i
    print(c)

sum(12,34,56,33)


#keyword variable-length arguments
def person(name, **kwargs):#passing multiple arguments with the help of keywords
    print(name)
    for i, j in kwargs.items():
        print(i,j)

person('mohit', age=23, city='delhi', country='india')