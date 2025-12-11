def DisplayMenu():
    print()
    print("A: Look up a telephone number")
    print("B: Add a new name and telephone number:")
    print("C: Edit a telephone number")
    print("D: Delete an entry")
    print("E: Print phone directory in name sequence")
    print("F: Quit")
    print()

def UserChoice():
    choice = input("Enter you Choice: ")
    while choice not in ["A","B","C","D", "E", "F"]:
        choice = input("Enter your choice(A-F): ")
    return choice

def FindTelNumber(phonebook):
    name = input("Enter a name to find telephone extension: ")
    if name in phonebook:
        print(name+"'s extension is"+str(phonebook[name]))
    else:
        print("Name not found")

def AddNewEntry(phonebook):
    name = input("Enter name for new entry: ")
    if name in phonebook:
        print("Name is already in Phone Book")
    else:
        extension  = input("Enter new telephone extension: ")
        phonebook[name] = extension

def ChangeExtension(phonebook):
    name = input("Enter new name whose extension will change: ")
    if name in phonebook:
        extension = input("Enter new telephone extension: ")
        phonebook[name] = extension
    else: 
        print("Name not found")

def DeleteEntry(phonebook):
    name = input("Enter name to delete: ")
    if name in phonebook:
        del phonebook[name]
    else: 
        print("Name not found")

def PrintByName(phonebook):
    for name in sorted(phonebook.keys()):
        print(name, phonebook[name])

#mainprogram
PhoneDirectory = {"Rodion": 10, "Dima": 11, "Vassilis": 12}
choice = ""
while choice != "F":
    DisplayMenu()
    choice = UserChoice()
    if choice == "A":
        FindTelNumber(PhoneDirectory)
    if choice == "B":
        AddNewEntry(PhoneDirectory)
    if choice == "C":
        ChangeExtension(PhoneDirectory)
    if choice == "D":
        DeleteEntry(PhoneDirectory)
    if choice == "E":
        PrintByName(PhoneDirectory)
print("Goodbye")

