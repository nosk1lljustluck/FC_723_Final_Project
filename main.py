""" 
    FC 723 Project
    
        - Apache Airlines Software for Burak757 Aircraft
        - Has CLI (command line interface) menu
        - works based on 5 main functionalities
            - CheckAvailability()
            - BookSeat()
            - FreeSeat()
            - ShowBookingStatus()
            - Exit()
"""

#import random and string modules, to generate 8 character random reference number
import random
import string

""" 
    global dictionary to hold data about all seats and floor aisle, 
    where the key is the name of the seat (eg. 12A) and the value is the object of the Seat Class (memory address of that object)
    in case of floor aisle, the key will be the number of the column and the X (e.g. 12X) as well as the name.
"""
Layout_Dict={}

"""
    global dict to hold data about all customers
    where the key will be the Random Booking Reference generated and
    the value will be the object of that customer class
""" 
Customer_Database = {}

#global set to store Booking References
Booking_References = set()

#class to hold data about one Seat
class Seat:
    
    #constructor method to initiliaze name and status of the seat
    def __init__(self, name, status):
        self.name=name
        self.status=status

#class to hold data about Customers
class Customer:
    
    #constructor method for that class with all needed attributes
    def __init__(self, passport, first_name, last_name, seat_number, booking_ref):
        self.passport = passport
        self.first_name = first_name
        self.last_name = last_name
        self.seat_number = seat_number
        self.booking_ref = booking_ref
        
#the function to populate the dict with initial layout of Burak757 aircraft
def populateDict():
    #possible list of letters to be used in seat numbering, X denotes the floor aisle
    letters=["A","B","C","X","D","E","F"]
    
    for letter in letters:
        #iterate through 1 to 80 to get the number in seats
        for column_number in range(1,81):
            #name of the seat
            name=f"{column_number}{letter}"
            #initially all seats are free
            status="F"
            
            #if it is in the floor aisle reassignt the status to X
            if letter=="X":status="X"
            
            #reassign the statuses of seats in storage area
            if (column_number==77 or column_number==78) and (letter=="D" or letter=="E" or letter=="F"):
                status="S"
            
            #create the object of that seat
            object_seat=Seat(name, status)
            
            #populate the dict
            Layout_Dict[name]=object_seat
    
#function to get the status of any chosen seat    
def CheckAvailability(seat_number):
    #retrieve the object of that seat from the dict
    seat_object=Layout_Dict[seat_number]
    
    #return the status of that seat
    return seat_object.status



#function to book a seat
def BookSeat(seat_number):
    
    #first check whether it is free
    status=CheckAvailability(seat_number)
    
    #if it is free change its status to R
    if status=="F":
        seat_object=Layout_Dict[seat_number]
        
        #generate Random Booking Reference to store it as its status
        reference=generateBookingReference()
        
        #get the customer data as input from the user
        passport = input("Enter passport number: ")
        first_name = input("Enter first name: ")
        last_name = input("Enter last name: ")
        
        #store booking as seat's status
        seat_object.status=reference
        
        #update it on the dict
        Layout_Dict[seat_number]=seat_object
        
        #store the customer information on the database
        customer = Customer(passport, first_name, last_name, seat_number, reference)
        Customer_Database[reference] = customer
        
        print("Seat has been successfully booked!")
    else:
        print("Seat cannot be booked, it has either already been booked, or it is on storage and floor area")



#function to free a seat that has already been reserved
def FreeSeat(seat_number):
    #first check whether it is reserved
    status=CheckAvailability(seat_number)
    
    #if it is anything other than ["F", "X", "S"], free the seat change its status to F
    if status not in ["F", "X", "S"]:
        #get the reference stored in its status
        reference=status
        
        #remove the customer data from the database
        if reference in Customer_Database:
            del Customer_Database[reference]
        
        #change its status to F
        seat_object=Layout_Dict[seat_number]
        seat_object.status="F"
        #update it on the dict
        Layout_Dict[seat_number]=seat_object
        print("Seat has been successfully freed!")
    else:
        print("Seat cannot be freed, it is either already free, or it is on storage and floor area")


#function to show booking status (prints out the whole layout as 80x7 matrix, 80 columns and 7 rows)
def ShowBookingStatus():
    #possible list of letters to be used in seat numbering, X denotes the floor aisle
    letters=["A","B","C","X","D","E","F"]
    
    #iterate through letters
    for letter in letters:
        
        print(f"{letter}  ", end="")  # row label
        
        #run loop from 1 to 80
        for column_number in range(1, 81):
            #name of the seat
            name=f"{column_number}{letter}"
            
            #print the status of the seat with space at the end
            print(Layout_Dict[name].status, end=" ")
        
        #break the line
        print()

#additional requirement found, which finds the first available seat from the global dict
def FindFirstAvailableSeat():
    for seat in Layout_Dict.values():
        if seat.status == "F":
            print(f"First available seat is: {seat.name}")
            return
    
    print("No available seats found.")

#displayMenu function for CLI menu
def displayMenu():
    
    #all functions that user can choose
    print("\n===== Apache Airlines Seat Booking System =====")
    print("1. Check Seat Availability")
    print("2. Book a Seat")
    print("3. Free a Seat")
    print("4. Show Booking Status")
    print("5. Exit")
    print("6. Find First Available Seat")



#function to validate the user input
def getSeatInput():
    seat = input("Enter seat number (e.g., 12B): ").upper()
    if seat not in Layout_Dict:
        print("Invalid seat number. Please try again.")
        return None
    return seat


#when user wants to check the status of a seat, function to describe its status
def interpretStatus(status):
    if status=="F":
        return "Free"
    elif status=="R":
        return "Reserved"
    elif status=="S":
        return "Storage Area"
    elif status=="X":
        return "Floor Aisle"

#function to generate Random Booking references when the user books a seat
def generateBookingReference():
    """
    This function generates a unique 8-character alphanumeric booking reference.
    
    Logic:
    1. Define a pool of characters (A-Z and 0-9)
    2. Randomly select 8 characters
    3. Join them into a string
    4. Check if already exists in Booking_References set
    5. If exists → regenerate
    6. If unique → store and return
    """
    
    #create a list of possible characters that can be used
    characters = string.ascii_uppercase + string.digits
    
    while True:
        # generate random 8-character string
        reference = ''.join(random.choice(characters) for _ in range(8))
        
        # check uniqueness
        if reference not in Booking_References:
            Booking_References.add(reference)
            return reference

#main program Loop for CLI menu untill it is terminated
def main():
    while True:
        #run the Menu
        displayMenu()
        
        choice = input("Select an option (1-5): ")
        
       #check availability of seat using the function
        if choice == "1":
            seat = getSeatInput()
            if seat:
                #retrieve the status using CheckAvailability function
                status = CheckAvailability(seat)
                print(f"Seat {seat} is {interpretStatus(status)}")
        
        #BookSeat
        elif choice == "2":
            seat = getSeatInput()
            if seat:
                #run the BookSeat function
                BookSeat(seat)
        
        #FreeSeat
        elif choice == "3":
            seat = getSeatInput()
            if seat:
                #run the FreeSeat function
                FreeSeat(seat)
        
        #Show Full Layout with statuses
        elif choice == "4":
            print("\nCurrent Seating Layout:\n")
            #run the ShowBookingStatus() function
            ShowBookingStatus()
        
        #Exit the Program
        elif choice == "5":
            print("Program terminated successfully.")
            break
        
        #when user wants to find the first available seat, call that function
        elif choice == "6":
            FindFirstAvailableSeat()
        
        #Handling the invalid menu input
        else:
            print("Invalid choice. Please select a number from 1 to 5.")


#populate the dict
populateDict()
#run the main loop
main()