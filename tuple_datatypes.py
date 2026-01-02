#creating tuple
tup = ()
print(tup) # empty tuple

tup1 = ("Rajat", 27, True, 94.2)
print(tup1)

tup2 = tuple([1,2,3,4,5]) 
print(tup2) # ('Rajat', 27, True, 94.2)

tup3 = tuple("Rajat")
print(tup3) # ('R', 'a', 'j', 'a', 't')

tup4 = (1,2,3)
tup5 = ('a','b','c')
tup6 = (tup4 + tup5)
print(tup6) # (1, 2, 3, 'a', 'b', 'c') # tuple concatanation

tup7 = (2,3) * 2
print(tup7) # (2, 3, 2, 3)

print("Tuple count of tup3" , tup3.count('a')) # Tuple count of tup3 2
print(tup3.index('j')) # 2

# Access the tuple

tup8 = (1,2,3,4,'a','b','c')
print(tup8[3]) # 4
print(tup8[1:4]) # (2, 3, 4)
print(tup8[::-1]) # ('c', 'b', 'a', 4, 3, 2, 1)
print(tup8[3:]) # (4, 'a', 'b', 'c')

# tuple packing and unpacking
tup10 = (1,2,3,4,5)
a, *b , c = tup10
print(a) # 1
print(b) # [2, 3, 4]
print(c) # 5

# delete a tuple
tup9 = (1,2,3,4)
#del tup9[2] # 'tuple' object doesn't support item deletion
del tup9
print(tup9) # we can delete whole tuple but not its one value

