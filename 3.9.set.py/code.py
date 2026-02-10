# Set :
# set is a collection of items which can be of any data type
# set is unordered and unindexed
# set is mutable
# set is used to store unique values

# set1 ={"why", "are", "you", "here"}
# print(set1)

a = {1,2,3,4,6,8}
b = {3,5,6,7,9,8}
#--------set operators------------#
print(a | b) # union
print(a & b)  # intersection

print(a - b)  # difference

print(a ^ b)  #symmetric difference

print(a <= b) #subset
 
print(a >= b)  #superset


#-------Adding elements------------#
a.add(7)  # Add element
print(a)

a.update([11,21]) # update element
print(a)

#---------removing element------#
a.remove # error if no exist
a.discard # no error
a.pop  # random element
a.clear # wipe all list elememe
