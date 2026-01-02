"""
# creating set

set1  = {1,2,'Rajat', 2, False, True}
print(set1) # {False, 1, 2, 'Rajat'}

set2 = set([1,2,3,2,4,5])
print(set2) # {1, 2, 3, 4, 5}

set3 = set((2,2,3,4,5))
print(set3) # {2, 3, 4, 5}

set4 = set({"name": "rajat", "age" : 27, "company":"Mindfire"})
print(set4) # {'age', 'name', 'company'}

set5 = set("Rajat")
print(set5) # {'j', 'a', 'R', 't'}

"""
# Adding element( add(e), update({e1,e2,e3}) )

set = set()  # empty set
set.add(2)
set.update({3,4,5,3,6})
print(set) # {2, 3, 4, 5, 6}

set.remove(3)
print(set) # {2, 4, 5, 6}

set.discard(5)
print(set) # {2, 4, 6}

print(set.pop()) # 2

# Access

for el in set:
    print(el, end = " ") # 2 4 6

print(2 in set)   # True 

# frozenset - to make set immutable

fset = frozenset({1,2,3,4,5,4})
print(fset) # frozenset({1, 2, 3, 4, 5})

fset1 = frozenset([2,4,6,8,0,2])
print(fset1) # frozenset({0, 2, 4, 6, 8})

fset.add(9)
print(fset) # 'frozenset' object has no attribute 'add'
