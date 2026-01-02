x = 10
assert x > 2
print("x is positive ") #  x is positive

#assert x >12 # AssertionError
#print("x is positive")

# assert x >12, "x must be positive" # AssertionError: x must be positive

# Validating Assumptions
def divide(a, b):
    assert b != 0, "Denominator must not be zero"
    return a / b

print(divide(10, 2))   # Works 5
print(divide(10, 0))   # Fails AssertionError: Denominator must not be zero

# in loops
nums = [1, 2, 3, -4, 5]

for n in nums:
    assert n > 0, f"Negative number found: {n}"
    print(n) # 1 2 3 Negative number found: -4
