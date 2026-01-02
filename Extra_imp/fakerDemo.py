from faker import Faker

fake = Faker()
print(fake.name())
print(fake.address())
print(fake.email())
print(fake.phone_number())
print(fake.company())

# to create multiple value at once 
for _ in range(5):
    print(fake.name(), "|", fake.email(), "|", fake.address())

# to create profile
profiles = fake.simple_profile()    
print(profiles)

square = lambda x : x*x 
print(square)