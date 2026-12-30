print("Salon System")
print("1. Haircut")
print("2. Braiding")
print("3. Manicure")
print("4. Pedicure")
print("5. Hair colouring")
print("6. Hair treatment")
choice = input("Choose a service number: ")
print("You choose:", choice)
if choice == "1":
    print("Haircut selected")
elif choice == "2":
    print("Braiding selected")
elif choice == "3":
    print("Manicure selected")
elif choice == "3":
    print("Manicure selected")
elif choice == "4":
    print("Pedicure selected")
elif choice == "5":
    print("Hair colouring selected")
elif choice == "6":
    print("Hair treatment selected")
else:
    print("invalid choice")
name = input("Enter your name: ")
phone =input("Enter your phone number: ")
print(" Thank you,", name)
date = input("Enter booking date: ")
print("Booking confirmed for", date)
file = open("bookings.txt", "a")
file.write(name + " " + phone + " " + date + chr(10))
file.close()
