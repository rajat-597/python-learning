import re

text = "My phone number is 123-456-7890"

pattern = r"\d{3}-\d{3}-\d{4}"

match = re.search(pattern, text)


if match:
    print("Phone number found:", match.group())

text = "apple banana apricot avocado berry"
pattern = r"\ba\w*"
words = re.findall(pattern, text)
print(words)

# find all vowels
text1 = "apple banana orange umbrella eagle cat"
pattern = r"\b[aeiou]\w*"
vowels = re.findall(pattern, text1)
print(vowels)

# Extract all numbers from a string
text2 = "There are 12 apples, 5 bananas, and 100 cherries."
pattern = r"\d+"
num = re.findall(pattern, text2)
print(num)