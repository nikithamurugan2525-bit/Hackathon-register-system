# Tuples are similar to lists, but unlike lists, they cannot be changed after their creation
# tuple are immutable order  collection of elements

# creation of tuples
a = (1,2,3,4,5)
print(a)

li = [10,20,30,40,50]
print(tuple(li))

tupe = ("apple",3.4,"orange",1,"python")
print(tupe) # creation of tuple with mixed data types

# accessing the tuple element

tupe = ("python")
print(tupe[0])
print(tupe[1:5])
tup ="python","ML","AI"
a,b,c = tup
print(a)
print(b)
print(c)

# tuple concatenation

tup = (1,2,4,5,6,)
lis = [2,4,6,8,10]
print(tuple[li])
my_tuple = tup + tuple(li)
print(my_tuple)

# slicing the tuples
a = (2,4,6,8,10,12,14)
print(a[:])
print(a[::-1]) # reverse the tuple
print(a[1:7:2]) # slicing by the size of the tuple of elements

#  tuples are immutable, we cannot delete individual elements of a tuple. However, we can delete an entire tuple using del statement.
tup = (0, 1, 2, 3, 4)
del tup # which raises an error not defining the tuple varabile

# unpacking the tuple with '*' asterik
tup = (1, 2, 3, 4, 5)

a, *b, c = tup

print(a)
print(b)
print(c)
tup = (1, 2, 3)
print(2 * tup)
