


# def hello():
#     print("Hello World")
#     for i, item in enumerate(range(10)):
#         print(f"Index {i}---> Data {item}")
#
# hello()
#

#
# def add(a,b):
#     return a+b
#
# summ  = add(1,2)
# print(summ)



#
# def squre(num):
#     return num**2;

""" 
we are learning about functions in python
ok
"""
# print(f"Squre of {3} is {squre(3)}")




# 4. Default Parameters


# def greet(name="World"):
#     print(f"Hello, {name}!")
#
# greet("Avinash")


# # WRONG - Dangerous!
# def add_item_wrong(item, my_list=[]):
#     my_list.append(item)
#     return my_list
#
# # RIGHT - Safe approach
# def add_item_correct(item, my_list=None):
#     if my_list is None:
#         my_list = []
#     my_list.append(item)
#     return my_list
#
# # Demonstrate the problem
# list1 = add_item_wrong("apple")
# list2 = add_item_wrong("banana")  # This will have both items!
# print(list2)  # Output: ['apple', 'banana'] - Not what we expected!






# 6. Variable-Length Arguments (*args and **kwargs)
# 6. Variable-Length Arguments (*args and **kwargs)
# 6. Variable-Length Arguments (*args and **kwargs)
# 6. Variable-Length Arguments (*args and **kwargs)

##*args - Variable Positional Arguments
# def add_numbers(*args):
#     total=0
#     for number in args:
#         total=total+number
#     return total
#
#
# summ= add_numbers(1,2,3,4,5,6,7,8,9,10)
# print(summ)




# # **kwargs - Variable Keyword Arguments
# def create_student(**kwargs):
#     student = {}
#     for key, value in kwargs.items():
#         student[key] = value
#     return student
#
#
# student1 = create_student(name="Alice", age=20, major="Computer Science")
# student2 = create_student(name="Bob", grade=95, semester="Fall")
# student3 = create_student(name="Avinash", grade=95, course="B-Tech", Batch="IT" ,semester="Pass")
#
# print(student1)
# print(student2)
# print(student3)




# # Combining All Parameter Types
#
# def complex_function(a, b=10, *args, **kwargs):
#     print(f"a: {a}, b: {b}")
#     print("Positional args:", args)
#     print("Keyword args:", kwargs)
#     return a + b + sum(args)
#
# result = complex_function(5, 20, 1, 2, 3, name="Alice", age=30)
# print("Result:", result)




# # Lambda Functions
# # Lambda Functions
# # Lambda Functions
# # Lambda Functions
#
# def add(a,b):
#     return a+b
#
# print(add(1,2))
#
# #lamda function
# add2 = lambda a,b: a+b
# print(add2(1,5))
#
#
# square_num = lambda x: x**2
# print(square_num(5))
#
#
# numbers =[1,2,3,4,5]
#
# square = list(map(lambda x: x ** 2, numbers))
# print(square)
# print(type(square))








def factorial(n):
    if n==0:
        return 1
    return n*factorial(n-1)


print(factorial(5))



def fibonacci(n):
    if n==0:
        return 1
    if n==1:
        return 1
    return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(5))


for i in range(10):
    print(f"F({i}) = {fibonacci(i)}")



def UseOftryCatch():
    try:
        a=5
        b=0
        c=a/b
        print(c)
    except ZeroDivisionError:
        return print("You can't divide by zero")


UseOftryCatch()
