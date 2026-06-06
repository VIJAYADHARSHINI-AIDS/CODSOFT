contacts = {}

# Load saved contacts
try:
    file = open("contacts.txt", "r")
    for line in file:
        name, phone, email = line.strip().split(",")
        contacts[name] = [phone, email]
    file.close()
except:
    pass

while True:
    print("\n===== MANIKANDAN'S CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")

        contacts[name] = [phone, email]

        file = open("contacts.txt", "w")
        for n, data in contacts.items():
            file.write(f"{n},{data[0]},{data[1]}\n")
        file.close()

        print("Contact Added Successfully!")

    elif choice == "2":
        if len(contacts) == 0:
            print("No Contacts Found")
        else:
            print("\nSaved Contacts:")
            for n, data in contacts.items():
                print("Name :", n)
                print("Phone:", data[0])
                print("Email:", data[1])
                print("-------------------")

    elif choice == "3":
        name = input("Enter Name to Search: ")

        if name in contacts:
            print("Name :", name)
            print("Phone:", contacts[name][0])
            print("Email:", contacts[name][1])
        else:
            print("Contact Not Found")

    elif choice == "4":
        name = input("Enter Name to Delete: ")

        if name in contacts:
            del contacts[name]

            file = open("contacts.txt", "w")
            for n, data in contacts.items():
                file.write(f"{n},{data[0]},{data[1]}\n")
            file.close()

            print("Contact Deleted")
        else:
            print("Contact Not Found")

    elif choice == "5":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid Choice")