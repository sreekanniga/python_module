class FlightReservationSystem:
    def __init__(self):
        self.users={}
        self.bookings={}
        self.flights={
            "F101":{"from":"Chennai","to":"Delhi","seats":5},
            "F102":{"from":"Madurai","to":"Mumbai","seats":3}
        }
    def signup(self):
        print("SIGN UP")
        username=input("Enter Username:")
        if username in self.users:
            print("Username already exists")
            return
        password=input("Enter Password:")
        self.users[username]=password
        print("Signup Successful")
    def signin(self):
        print("SIGN IN")
        username=input("Enter Username:")
        password=input("Enter Password:")
        if username in self.users:
            if self.users[username]==password:
                print("Login Successful")
                self.p_dashboard(username)
            else:
                print("Incorrect Password")
        else:
            print("User not found")
    def p_dashboard(self,current_user):
        while True:
            print("1.Check Availability")
            print("2.Book Ticket")
            print("3.Cancel Ticket")
            print("4.Status Checking")
            print("5.Logout")
            p_choice=input("Enter Choice:")
            if p_choice=="1":
                self.check_availability()
            elif p_choice=="2":
                self.book_ticket(current_user)
            elif p_choice=="3":
                self.cancel_ticket(current_user)
            elif p_choice=="4":
                self.status_checking(current_user)
            elif p_choice=="5":
                print("Logging Out")
                break 
            else:
                print("Invalid Choice")
    def check_availability(self):
        print("Available Flights")
        print("FlightNo","From","To","Seats")
        for flight in self.flights:
            print(
                flight,
                self.flights[flight]["from"],
                self.flights[flight]["to"],
                self.flights[flight]["seats"]
                )
    def book_ticket(self,current_user):
        f_num=input("Enter Flight Number:")
        if f_num in self.flights:
            if self.flights[f_num]["seats"]>0:
                self.flights[f_num]["seats"]-=1
                if current_user not in self.bookings:
                    self.bookings[current_user]=[]
                self.bookings[current_user].append(f_num)
                print("Ticket Booked Successfully")
            else:
                print("No Seats Available")
        else:
            print("Invalid Flight Number")
    def cancel_ticket(self,current_user):
        f_num=input("Enter Flight Number:")
        if f_num in self.flights:
            if current_user in self.bookings and f_num in self.bookings[current_user]:
                self.bookings[current_user].remove(f_num)
                self.flights[f_num]["seats"]+=1
                print("Ticket Cancelled Successfully")
            else:
                print("You did not book this flight")
        else:
            print("Invalid Flight Number")
    def status_checking(self,current_user):
        if current_user in self.bookings and self.bookings[current_user]:
            print("Your Bookings:")
            for flight in self.bookings[current_user]:
                print(flight)
        else:
            print("No Bookings Found")
    def cashier_section(self):
        while True:
            print("1.Approve Ticket")
            print("2.Cancel Ticket")
            print("3.Exit")
            c_choice=input("Enter Choice:")
            if c_choice=="1":
                if self.bookings:
                    print("Approved Tickets:")
                    for user in self.bookings:
                        print(user,self.bookings[user])
                else:
                    print("no Bookings Available")
            elif c_choice=="2":
                username=input("Enter Username:")
                f_num=input("Enter Flight Number:")
                if username in self.bookings and f_num in self.bookings[username]:
                    self.bookings[username].remove(f_num)
                    self.flights[f_num]["seats"]+=1
                    print("Ticket Cancelled by Cashier")
                else:
                    print("Invalid Details")
            elif c_choice=="3":
                print("Exiting Cashier Section")
                break
            else:
                print("Invalid Choice")
    def main_menu(self):
        while True:
            print("FLIGHT RESERVATION SYSTEM")
            print("1.Passenger")
            print("2.Cashier")
            print("3.Exit")
            choice=input("Enter Choice:")
            if choice=="1":
                while True:
                    print("1.Sign Up")
                    print("2.Sign In")
                    print("3.Back")
                    p_choice=input("Enter Choice:")
                    if p_choice=="1":
                        self.signup()
                    elif p_choice=="2":
                        self.signin()
                    elif p_choice=="3":
                        break
                    else:
                        print("Invalid Choice")
            elif choice=="2":
                self.cashier_section()
            elif choice=="3":
                print("Exit")
                break
            else:
                print("Invalid Choice")
system=FlightReservationSystem()
system.main_menu()
