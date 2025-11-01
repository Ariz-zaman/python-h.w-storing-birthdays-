
birthdays = {
    "srizony": "2010-04-12",
    "ARIZ": "2011-05-19",
    "FAHTEMA": "2011-09-05"
}

print("Birthdays stored:")
for name, bday in birthdays.items():
    print(name, "→", bday)

name = input("Enter a name to add: ")
date = input("Enter their birthday (YYYY-MM-DD): ")

birthdays[name] = date

print("\nUpdated birthday list:")
for name, bday in birthdays.items():
    print(name, "→", bday)
