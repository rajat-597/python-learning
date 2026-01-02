"""
#creating dictionary

d = {'a':1, 'b' : 2, 'c' : 3}
print(d) # {'a': 1, 'b': 2, 'c': 3}

d1 = dict(name = "Rajat", age = 27, company = "Mindfire")
print(d1) # {'name': 'Rajat', 'age': 27, 'company': 'Mindfire'}

d2 = dict([("name", "Rajat"), ("age", 27), ("first name", "Rajat")]) # lists of tuple
print(d2) # {'name': 'Rajat', 'age': 27, 'first name': 'Rajat'}

d3 = dict([["city", "Delhi"], ["country", "India"]]) # lists of list
print(d3) # {'city': 'Delhi', 'country': 'India'}

d4 = dict([("a","b")]) # string
print(d4) # {'a': 'b'}

set1 = {("a", 1), ("b", 2), ("c", 3)} # set
print(dict(set1)) # {'c': 3, 'a': 1, 'b': 2}

# Accesing and Adding dict data 
d5 = {"name" : "Ram", "id" : 101, "address" : "BBSR"}
print(d5["id"]) # 101
print(d5.get("address")) # BBSR

d5["pin"] = 751220 # {'name': 'Ram', 'id': 101, 'address': 'BBSR', 'pin': 751220}
print(d5)

d5.update({"gender": "Male", "isMarried" : False})
print(d5) # {'name': 'Ram', 'id': 101, 'address': 'BBSR', 'pin': 751220, 'gender': 'Male', 'isMarried': False}

# Remove Element

del d5['pin']
print(d5) # {'name': 'Ram', 'id': 101, 'address': 'BBSR', 'gender': 'Male', 'isMarried': False}

d5.pop("gender")
print(d5) # {'name': 'Ram', 'id': 101, 'address': 'BBSR', 'isMarried': False}

print(d5.popitem()) # ('isMarried', False)
print(d5) # {'name': 'Ram', 'id': 101, 'address': 'BBSR'}

# iterating dict element
for key in d5.keys():
    print(key, end = " ") # name id address
 
print() 

for value in d5.values():
    print(value, end = " ") # Ram 101 BBSR

print()

for key, value in d5.items():
    print(key , value , end = " ") # name Ram id 101 address BBSR

"""

# Dictionary comprehenion

#Let’s say you want to create a dictionary where keys are numbers, and values are their squares.

squares = {num : num* num for num in range(1,6)}
print(squares) # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

square = {}
for num in range(1,6):
    square[num] = num*num
print(square)    # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Dictionary comprehension with condition. Let’s make a dictionary only for even numbers: print even square

numbers = [1,2,3,4,5,6,7,8]
even_no = {num : num for num in numbers if num% 2 == 0}
even_no_square = {num : num*num for num in numbers if num% 2 == 0}
print(even_no) # {2: 2, 4: 4, 6: 6, 8: 8}
print(even_no_square) # {2: 4, 4: 16, 6: 36, 8: 64}

# Transforming data (convert value to uppercase)

names = ["Rajat","Ram","Rahul", "Satyam", "Mohit", "Kunmum", "Santosh"]
mydict = {name: name.upper() for name in names}
print(mydict) # {'Rajat': 'RAJAT', 'Ram': 'RAM', 'Rahul': 'RAHUL', 'Satyam': 'SATYAM', 'Mohit': 'MOHIT', 'Kunmum': 'KUNMUM', 'Santosh': 'SANTOSH'}

# Using zip() with two lists : You can combine two lists into a dictionary

keys = ['a', 'b', 'c']
values = [10, 20, 30]

mydict2 = {k: v for k,v in zip(keys,values) }
print(mydict2) # {'a': 10, 'b': 20, 'c': 30}

# swapping keys and values
old_dict = {'a': 1, 'b': 2, 'c': 3}
new_dict = {v: k for k, v in old_dict.items()}
print(new_dict) # {1: 'a', 2: 'b', 3: 'c'}

# Filter out entries with low marks:
marks = {'Rajat': 90, 'Neha': 45, 'Rohan': 80} 
passed = {name: score for name, score in marks.items() if score >= 50}
print(passed) # {'Rajat': 90, 'Rohan': 80}

# filter where discount >35
discount_dict = {'Rajat' : 40, 'kumar' : 30 , 'Sahoo' : 50}
new_discount_dict = {name : disc for name, disc in discount_dict.items() if disc > 35 }
print(new_discount_dict) # {'Rajat': 40, 'Sahoo': 50}

marks1 = {'Rajat': 90, 'Neha': 45, 'Rohan': 80} 
passed_stud = {name:score for name, score in marks1.items() if score>50}
print(passed_stud)
