# Array

import array as arr

li = [1,2]
a = arr.array('i', li)
print(a) # array('i', [1, 2])
print(*a) # 1 2

a.insert(0,0)
print(*a) # 0 1 2

a.append(3)
print(*a) # 0 1 2 3

a.extend([4,5,6,7])
print(*a) # 0 1 2 3 4 5 6 7

# Access element
print(a[2]) # 2
print(a[2:6]) # array('i', [2, 3, 4, 5])
print(a[:2]) # array('i', [0, 1])
print(a[2:]) # array('i', [2, 3, 4, 5, 6, 7])
print(a[:]) # array('i', [0, 1, 2, 3, 4, 5, 6, 7])
print(a[:-1]) # array('i', [0, 1, 2, 3, 4, 5, 6])
print(a[::-1]) # array('i', [7, 6, 5, 4, 3, 2, 1, 0])

# Remove
a.remove(5)
print(*a) # 0 1 2 3 4 6 7

a.pop()
print(*a) # 0 1 2 3 4 6

#searching(index(ele))
print(a.index(6)) # 5

#update
a[5] = 5
print(*a) # 0 1 2 3 4 5

# reverse
a.reverse()
print(*a) # 5 4 3 2 1 0

print(a.count(4)) # 1

