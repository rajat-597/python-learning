import datetime

# get today date

today = datetime.date.today()
print(today) # 2025-11-11
print(today.year) # 2025
print(today.month) # 11
print(today.day) # 11

# Create a specific date
d= datetime.date(2022,5,3)
print(d) # 2022-05-03

# Working with Time
t = datetime.time(18,30,20)
print(t) # 18:30:20
print(t.hour) # 18
print(t.minute) # 30
print(t.second) # 20

# working with date + time
now = datetime.datetime.now()
print(now)        # e.g., 2025-11-10 18:20:35.456789

specific = datetime.datetime(2025, 5, 20, 10, 30)
print(specific)   # 2025-05-20 10:30:00

# working with timedelta
from datetime import datetime, timedelta

today = datetime.now()
print("Today:", today)

tomorrow = today + timedelta(days=1)
print("Tomorrow:", tomorrow)

one_week_ago = today - timedelta(weeks=1)
print("One week ago:", one_week_ago)

one_year_later = today + timedelta(days=365)
print("one years later ", one_year_later)

#Note : timedelta(days=0, seconds=0, microseconds=0, milliseconds=0, minutes=0, hours=0, weeks=0)

# Formatting and Parsing Dates (strftime / strptime)
# Format datetime → string

now = datetime.now()
print(now)
formatted = now.strftime("%d-%m-%y %H:%M:%S")
print("formatted time ", formatted) # formatted time  11-11-25 11:30:14

# parse string → datetime
dt_string = "15/08/2025 14:30:00"
parsed = datetime.strptime(dt_string, "%d/%m/%Y %H:%M:%S")
print(parsed) # 2025-08-15 14:30:00

