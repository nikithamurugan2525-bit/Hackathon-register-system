# creation of sets

set_1 = {1,2,3,4,5}
print(set_1)

# empty set creation
a = set()
var = a
print(var)
print(type(a))

# converting list to set
a = [1, 2, 3, 4, 2, 3, 5] # which also removes the duplicated values
b = set(a)
print(b)

#convertig tuple into set
tup = (1, 2, 3, 4, 2, 3, 5)
a = set(tup)
print(a)

# range with set
a = set(range(0, 11))
print(a)

# converting dict to set
d = {'a': 1, 'b': 2, 'c': 3}
a = set(d)
print(a)
a.add('e')
print(a)
a.update('f','h')
print(a)

# Using Remove Method
set1 = {1, 2, 3, 4, 5}
set1.remove(3)
print(set1)

# Attempting to remove an element that does not exist
try:
    set1.remove(10)
except KeyError as e:
    print("Error:", e)

# Using discard() Method
set1.discard(4)
print(set1)

# Attempting to discard an element that does not exist
set1.discard(10)  # No error raised
print(set1)


# Creating a frozenset from a list
fset = frozenset([1, 2, 3, 4, 5])
print(fset)

# Creating a frozenset from a set
set1 = {3, 1, 4, 1, 5}
fset = frozenset(set1)
print(fset)
set1.add(9)
print(set1)