# list is used in a squre brackets within double or single columns
# list is a collection of items which can be of any data type
# list is ordered and changeable

# list1 =["apple","banana","kiwi"]
# list1[1] = "pear"
# print(list1)


# print(list1[0])
# print(list1[1])


Fruits = ["Apple","banana","cherry","eggplant"]
# ----------------- Adding elements----------------#
# Adding element at the last of the row
Fruits.append("mango")

# Adding element and desired position
Fruits.insert(1, "Wasabi")

# Adding  extra elemnts for the existing list elements 
Fruits.extend(["strawberry", "blueberry"])

#----------------- Removing Emelents-----------------#

# Removing element by value
Fruits.remove("banana")

# remove element by index 
Fruits.pop(1)
# remove element at the end of the list 
Fruits.pop()

#--------------------------Searching elements--------#
# Searching elements by if and else
if "banana" in Fruits:
    print("ok")
else:
    print("Add elements")     
# counting items on the list
Fruits.count
print(Fruits)

#------------------- Sorting the elements-------------#
# Sorthing elements by alphabets.
Fruits.sort()
print(Fruits)

# sorting fruits in desending order
Fruits.sort(reverse=True)
print(Fruits)

#-------------------updating fruits-------------------#
# update element by index
Fruits[1] = "wasabi"
print(Fruits)

# update Multiple element by index
Fruits[2:3] = ["blueberry", "jackfruit"]
print(Fruits)
