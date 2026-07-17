from datetime import datetime, date

# now = datetime.now()
# today = date.today()

# print(now)
# print(today)
# print(datetime.now().time())

# * Individual Components

# now = datetime.now()

# print(now.year)
# print(now.month)
# print(now.day)

# print(now.hour)
# print(now.minute)
# print(now.second)

# birthday = datetime(2005, 10, 21)
# print(birthday)

now = datetime.now()

# print(now.strftime("%d/%m/%y"))

# print(now.strftime("%A, %d %B %Y"))

date_formatted = datetime.strptime("15-07-2026", "%d-%m-%Y")
# print(date_formatted)

