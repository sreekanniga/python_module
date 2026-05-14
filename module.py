users={}
bookings={}
flights={
    "F101":{"from":"Chennai","to":"Delhi","seats":5},
    "F102":{"from":"Madurai","to":"Mumbai","seats":3}
}
while True:
    print("FLIGHT RESERVATION SYSTEM")
    print("1.Passenger")
    print("2.Cashier")
    print("3.Exit")
    choice=input("Enter Choice:")
    if choice=="1":
        print("Passenger Section")
        print("1.Sign Up")
        print("2.Sign In")
        print("3.Back")
        p_choice=input("Enter Choice:")
        if p_choice=="1":
            print("SignUp selected")
            Username=input("Enter Username:")
            Password=input("Enter Password:")
            users[Username]=Password
            print(users)
            print("SignUp Successful")
        elif p_choice=="2":
            print("SignIn selected")
            Username=input("Enter Username:")
            Password=input("Enter Password:")
            if Username in users:
                if users[Username]==Password:
                    print("Login Successful")
                    current_user=Username
                    while True:
                        print("PASSENGER DASHBOARD")
                        print("1.Check Availability")
                        print("2.Book Ticket")
                        print("3.Cancel Ticket")
                        print("4.Status Checking")
                        print("5.Exit")
                        p_dashboard=input("Enter Choice:")
                        if p_dashboard=="1":
                            print("Availability of Flights")
                            for flight in flights:
                                print(flight, flights[flight])
                        elif p_dashboard=="2":
                            f_num=input("Enter Flight Number:")
                            if f_num in flights:
                                if flights[f_num]["seats"]>0:
                                    flights[f_num]["seats"]-=1
                                    print("Ticket Booked Successfully")
                                    if current_user not in bookings:
                                        bookings[current_user]=[]
                                    bookings[current_user].append(f_num)
                                else:
                                    print("No seats available")
                            else:
                                print("Invalid Flight Number")
                        elif p_dashboard=="3":
                            f_num=input("Enter Flight Number:")
                            if f_num in flights:
                                if current_user in bookings and f_num in bookings[current_user]:
                                    bookings[current_user].remove(f_num)
                                    flights[f_num]["seats"]+=1
                                    print("Ticket Cancelled Successfully")
                                else:
                                    print("You did not book this flight")
                            else:
                                print("Invalid Flight Number")
                        elif p_dashboard=="4":
                            if current_user in bookings and bookings[current_user]:
                                print("Your Bookings:")
                                for f in bookings[current_user]:
                                    print(f)
                            else:
                                print("No bookings found")
                        elif p_dashboard=="5":
                            print("Logging Out")
                            break
                        else:
                            print("Invalid Choice")
                else:
                    print("Password is Incorrect")
            else:
                print("User not found")
        else:
            print("Go back")
    elif choice=="2":
        print("Cashier Section")
        while True:
            print("1.Approve Ticket")
            print("2.Cancel Ticket")
            print("3.Exit")
            c_choice=input("Enter Choice:")
            if c_choice=="1":
                if bookings:
                    print("Approved Tickets:")
                    for user in bookings:
                        print(user,"-",bookings[user])
                else:
                    print("No bookings available")
            elif c_choice=="2":
                u_name=input("Enter Username:")
                f_num=input("Enter Flight Number:")
                if u_name in bookings and f_num in bookings[u_name]:
                    bookings[u_name].remove(f_num)
                    flights[f_num]["seats"]+=1
                    print("Ticket Cancelled by Cashier")
                else:
                    print("Invalid details")
            elif c_choice=="3":
                print("Exiting Cashier Section")
                break
    elif choice=="3":
        print("Exit")
        break
    else:
        print("Invalid Choice")
        
        
    
        
    