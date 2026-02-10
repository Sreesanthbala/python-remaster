# dict 
# dict is a collection of key-value pairs


details ={
    "Name" : "Bala Sreesanth",
    "Age"  : "25",
    "email" : "sreesanthrocky79@gmail.com",
    "Gender" : "male",
    "course" : "MBA"
}

# print(MyDetails["Name"])
# print(MyDetails["Age"])
# print(MyDetails["email"])

print(details["Name"])
print(details.get("Age")) # get age details
print(details.keys()) # return all keys
print(details.items()) # return key value pairs


details.update({"Age" : 25}) # update the elements


details.update({"course": "MCA"})
print(details)


details.pop("Gender") # removing desired item
print(details)


