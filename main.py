import datetime
# staff
staff = [
    "Amina",
    "Brian",
    "Carol",

]
while True:
        print("1. Book 2. Search 3. View all 4.Mark Done 5.delete 6.total  7.unpaid 8.mark paid 9.edit 10.Exit")
        menu = input("Choose menu: ")
        if menu not in ["1","2","3","4","5","6","7","8","9","10"]:
            print("invalid menu, choose again")
            continue
        if menu == "10":
            break
        if menu == "2":
            search = input("Search name: ").lower()
            found = False
            file = open("bookings.txt", "r")
            for line in file:
                if search in line.lower():
                    print(line)
                    found = True
            file.close()
            if not found:
                  print("no booking found")
        if menu == "1":
                    services = {"1": ("Haircut",500), "2": ("Braiding",1250), "3": ("Manicure",900), "4": ("Pedicure",700), "5": ("Hair colouring",800), "6": ("Hair treatment",950)}
                    selected, total = [], 0
                    while True:
                        for k, (name, p) in services.items():
                            print(k, name, "-", p)
                        print("0 Done")
                        choice = input("Choose service: ")
                        if choice == "0":
                              if not selected:
                                    print("choose at least one service")
                                    continue
                              break
                        if choice not in services:
                            print("Invalid choice")
                            continue
                        name, p = services[choice]
                        if name in selected:
                              print("Already added")
                              continue
                        selected.append(name)
                        total += p
                        print(name, "added. Total:", total)
                        if input("Add another / pay for another? y/n: ") != "y":
                            break
                    while True:
                        try:
                            discount = int(input("Discount (0 if none): "))
                            if 0<= discount <= total:
                                  break
                            print("Discount must be 0 to", total)
                        except ValueError:
                            print("Numbers only")
                    final_total = total - discount
                    chosen, price = ", ".join(selected), final_total
                    print("To pay:", final_total)
                    print("choose staff")
                    print(staff)
                    staff_name = input("staff name")
                    name = input("Enter your name: ")
                    phone =input("Enter your phone number: ")
                    print(" Thank you,", name)
                    date = input("Enter booking date: ") 
                    print("Booking confirmed for", date)
                    print("1. paid cash 2. paid m-pesa")
                    print("staff", staff_name)
                    
                    pay = input("choose payment: ")
                    if pay == "1":
                          status = "Pending-Paid"
                          payment_method = "cash"
                          payment_date = str(datetime.date.today())
                    elif pay == "2":
                          status = "Pending-Paid"
                          payment_method = "mpesa"
                          payment_date = str(datetime.date.today())
                    else:
                        print("Invalid payment, booking not saved")
                        continue
                    file = open("bookings.txt", "a")
                    file.write(name + " " + phone + " " + date + " " + chosen + " " + staff_name + " " + str(price) + " " + status + " " + payment_method + " " + payment_date + chr(10))
                    file.close()
        elif menu == "3":
                    file = open("bookings.txt", "r")
                    print(file.read())
                    file.close()
        elif menu == "4":
                lines = open("bookings.txt").readlines()
                for i, line in enumerate(lines):
                    print(i + 1, line.strip())
                num = int(input("Number to mark Done: ")) - 1
                if 0 <= num < len(lines):
                        lines[num] = lines[num].replace("Pending", "Done")
                        open("bookings.txt", "w").writelines(lines)
                        print("Marked Done")
                else:
                        print("Wrong number")
        elif menu == "5":
            lines = open("bookings.txt").readlines()
            for i, line in enumerate(lines):
                print(i + 1, line.strip())
            num = int(input("Number to delete: ")) - 1
            if 0 <= num < len(lines):
                del lines[num]
                open("bookings.txt", "w").writelines(lines)
                print("Deleted")
            else:
                print("Wrong number")
        elif menu == "6":
            total = 0
            for line in open("bookings.txt"):
                if "paid" in line.lower() and "unpaid" not in line.lower():
                    for part in line.split():
                        if part.isdigit() and len(part) <= 5:
                            total = total + int(part)
                            break
            print("Total paid:", total)
        elif menu == "7":
            count = 0
            for line in open("bookings.txt"):
                if "unpaid" in line.lower() or "paid" not in line.lower():
                    print(line.strip())
                    count = count + 1
            if count == 0:
                print("No unpaid bookings")
        elif menu == "8":
                lines = open("bookings.txt").readlines()
                for i, line in enumerate(lines):
                    print(i, line.strip())
                num = int(input("Number to mark paid: "))
                if "unpaid" in lines[num].lower():
                    lines[num] = lines[num].replace("unpaid", "paid").replace("Unpaid", "paid")
                elif "paid" not in lines[num].lower():
                    lines[num] = lines[num].strip() + " paid\n"
                    open("bookings.txt", "w").writelines(lines)
                print("Marked paid")
        elif menu == "9":
                lines = open("bookings.txt").readlines()
                for i, line in enumerate(lines):
                    print(i, line.strip())
                num = int(input("Number to edit: "))
                print("Old:", lines[num].strip())
                new_date = input("New date: ")
                new_time = input("New time: ")
                parts = lines[num].split()
                for i, part in enumerate(parts):
                    if "/" in part:
                        parts[i] = new_date
                    if ":" in part:
                        parts[i] = new_time
                lines[num] = " ".join(parts) + "\n"
                open("bookings.txt", "w").writelines(lines)
                print("Booking updated")

                        
                    
                
                