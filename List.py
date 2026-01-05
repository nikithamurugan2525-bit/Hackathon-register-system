# creation of list
from idlelib.debugobj import myrepr

a = [1,2,3,4,6]
print(a)

b = [5]* 4 # creating repeated number of list elements
print(b)
c = list(("apple","mango","orange","grapes"))
print(c)  # using the built in funtion


# Accessing the list elements :

a = [1,2,3,4,5,"guva"]
print(a[:]) #print the whole list with the elements
print(a[0]) # print the first element of the list
print(a[-1]) # print the last element of the list
print(a[2:5]) # access the elements using slicing

# operations of the list :

a =  list((1,2,3,4,5))
a.append(10) # using the append() to add an element to the list/ added to the last position of the list
print(a)
a.append([2,4,6]) # adding list to an existing list
print(a)

# append using the loop
list = []
for i in range(5):
    list.append(i)
print(list)

# 2. extend ()
my_list = [10,20,30,40] # by extending the variable
n = [1,2,3,4]
my_list.extend(n) # the int object is not iterable so we can using the another list
print(my_list)
my_list.extend("dc")
print(my_list)

my_list =[12,23,34,56]
n = [9,98,87,76]
my_list += n  # this assignment operator is also used for the extend operation
print(my_list)

from itertools import chain #using module

a = [1, 2, 3]
n = [4, 5, 6]
a.extend(chain(n))
print(a)

a = ['a','b','c','d','e']
a.insert(0,'l')
print(a)

a.clear()
print(a)

# updating the list of elements
var = [12,23,56,77]
var[2] = 22
print(var)

# removing the elements in the list
a = [1,2,3,4,5,5]
a.pop() # Removes the element at a specific index or the last element if no index is specified.
print(a)
a.remove(1)
print(a) #Removes the first occurrence of an element


# List comprehension
squares = [x**2 for x in range(1, 6)]
print(squares)

cube = [x*x*x for x in range(1,5)]
print(cube)

# python stores the list
a = [1,2,3,4,5,5]
print(a[0])
print(a[1])
print(a[2]) # ways of storing the elements by their index position