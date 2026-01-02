print("we are going to learn Dictionary and sets")

 # Dictionary
"""
person = {} 
print(type(person)) # <class 'dict'>

person["name"] = "Rajat"
person["age"] = 25
person["id"] = 101

print(person) # {'name': 'Rajat', 'age': 25, 'id': 101}
print(list(person)) # ['name', 'age', 'id']
print(len(person)) # 3

"""
#set
"""
set1 = {1,2,3,4,5}
set2 = {3,4,5,6,7}

print(set1.union(set2)) # {1, 2, 3, 4, 5, 6, 7}
print(set1.intersection(set2)) # {3, 4, 5}

"""
# WAP to Store following word meanings in a python dictionary : table : “a piece of furniture” , “list of facts & figures” cat : “a small animal”

dict = {
    "table" : ["a piece of furniture" , "list of facts & figures"],
    "cat" : "a small animal"
}

print(dict)

#You are given a list of subjects for students. Assume one classroom is required for 1 subject. How many classrooms are needed by all students.
#"python, java, C++, python, javascript, java, python, java, C++, C"

courses = {"python", "java", "C++", "python", "javascript", "java", "python", "java", "C++", "C"}


print("Number of classroom needed is : " , len(courses))

#WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary & add one by one. Use subject name as key & marks as value.

marks = {}
mark1 = input("Enter mark1 ")
marks.update({"phy" : mark1})
mark2 = input("Enter mark2 ")
marks.update({"math" : mark2})
mark3 = input("Enter mark3 ")
marks.update({"chem" : mark3})

print(marks)

