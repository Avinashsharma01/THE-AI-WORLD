

# we will learn python data structure

# list
numbers1 = [1,2,3,4,5,6,7,8,9,10]
# empty list
a=[]
b= list()


# List with values
fruits = ["apple", "banana", "orange"]
mixed = [1, "hello", 3.14, True]
nested = [[1, 2], [3, 4], [5, 6]]


# # Accessing elements
# print(fruits[0])
# print(fruits[-1])
# print(fruits[1:3])

# # Adding elements
# fruits.append("grape")  #add to end
# print(fruits)
# fruits.insert(1, "red")
# print(fruits)
# fruits.extend(["1","2","3"])
# print(fruits)



# # Removing elements
# fruits.remove("banana")
# print(fruits)
# fruits.extend(["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
# print(fruits)
#
#
# popped = fruits.pop()
# print(popped)
# print(fruits)
#
#
# popped = fruits.pop(0)
# print(popped)
# print(fruits)

numbers2 = [6,7,3,10,5,1,2,8,9,4]
numbers2.sort()

print(numbers2)

numbers2.reverse()
print(numbers2)

squares = [x**2 for x in numbers2]
print(squares)

evens = [x for x in numbers2 if x%2 ==0]
print(evens)

































































































# tuple
numbers2 = (1,2,3,4,5,6,7,8,9,10)




# set
numbers3 = {1,2,3,4,5,6,7,8,9,10}




# dictionary
dict1 = {
    'a':1,
    'b':2,
    'c':3,
    'd':4,
}