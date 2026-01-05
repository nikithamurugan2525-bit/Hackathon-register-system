# creation of dictionary
dict_1 = {"Car" : "Thar","Model":"Mahendra","year":2018}
print(dict_1)

print(dict_1["Car"])

# updating the dic
dict_1["color"] = "black"
print(dict_1)

dict_1["Car"] = "swift"
print(dict_1)

# dictionary operation:
dict_1.pop("year")
print(dict_1)

del dict_1["Car"]
print(dict_1)
print(dict_1.popitem())

dict_1.clear()
print(dict_1)


# accessing the keys of a dict usig a key  keyword

dict_1 = {"Car" : "Thar","Model":"Mahendra","year":2018}
for key in dict_1:
    print(key)

# accessing the values of a dic through the value
for value in dict_1:
    print(value)

print("Accessing  through the keyword key value using the items() to iterate ")
for key,value in dict_1.items():
    print(key,value)





