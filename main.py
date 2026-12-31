# staff
staff = [
    "Amina",
    "Brian",
    "Carol",

]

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
    price =  500
elif choice == "2":
    print("Braiding selected")
    price = 1250
elif choice == "3":
    print("Manicure selected")
    price = 900
elif choice == "4":
    print("Pedicure selected")
    price = 700
elif choice == "5":
    print("Hair colouring selected")
    price = 800
elif choice == "6":
    print("Hair treatment selected")
    price = 950
else:
    print("invalid choice")
    price = 0
    exit()
print("price: ksh", price)
print("choose staff")
print(staff)
chosen = input("staff name")
name = input("Enter your name: ")
phone =input("Enter your phone number: ")
print(" Thank you,", name)
date = input("Enter booking date: ") 
print("Booking confirmed for", date)
print("staff", chosen)
file = open("bookings.txt", "a")
file.write(name + " " + phone + " " + date + " " + chosen + chr(10))
file.close()
