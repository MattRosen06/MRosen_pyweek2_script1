# Simple Python example using basic concepts

name = "Matt"  # global variable

def greet():
    global name
    age = 25
    print("Hello " + name + ", you are " + str(age) + " years old.")

x = 5
y = 20.5
is_student = True
fruits = ["apple", "banana", "cherry"]
person = {"name": "Matt", "age": 25}

print(type(x))
print(type(y))
print(type(is_student))
print(type(fruits))
print(type(person))

greet()


