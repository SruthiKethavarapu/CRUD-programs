# CRUD operations for travel domain

import os
import pickle 

FILENAME = "travellersRecords.dat"

MESSAGES = {
    "notFound": "Active PNR not found.\n",
    "noRecords": "No records found.\n",
    "duplicate": "PNR number already exists.\n"
}

class Traveller:
    def __init__(self, pnrNumber, travellerName, ticketFare, status=True):
        self.pnrNumber = pnrNumber
        self.travellerName = travellerName
        self.ticketFare = ticketFare
        self.status = status

def loadRecords():
    if os.path.exists(FILENAME):
        with open(FILENAME, "rb") as file:
            return pickle.load(file)
    return []

def saveRecords(records):
    with open(FILENAME, "wb") as file:
        pickle.dump(records, file)

def findTraveller():
    pnrNumber = input("Enter PNR number: ")
    records = loadRecords()
    for traveller in records:
        if traveller.pnrNumber == pnrNumber and traveller.status:
            return traveller, records
    return None, records

def createAccount():
    pnrNumber = input("Enter PNR number: ")
    travellerName = input("Enter traveller name: ")
    ticketFare = int(input("Enter ticket fare: "))
    records = loadRecords()
    traveller = Traveller(pnrNumber, travellerName, ticketFare)
    records.append(traveller)
    saveRecords(records)
    return 1

def showAllRecords():
    records = loadRecords()
    if not records:
        print(MESSAGES["noRecords"])
        return
    for i, traveller in enumerate(records, 1):
        print(f"Traveller {i} details:")
        print(f"PNR Number: {traveller.pnrNumber}")
        print(f"Traveller Name: {traveller.travellerName}")
        print(f"Ticket Fare: {traveller.ticketFare}")
        print(f"Status: {'Active' if traveller.status else 'Inactive'}\n")

def updateRecord():
    traveller, records = findTraveller()    
    if not traveller:
        return 0    
    print("1. Update name")
    print("2. Update price")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        traveller.travellerName = input("Enter new name of the traveller: ")
        saveRecords(records)
        return 1
    elif choice == "2":
        traveller.ticketFare = int(input("Enter new price of the ticket: "))
        saveRecords(records)
        return 1
    elif choice == "3":
        return -1  
    else:
        print("Enter valid choice")
        return 0

def deleteRecord():
    traveller, records = findTraveller()
    if traveller:
        choice = input("Enter y or n to delete the account: ")
        if choice.lower() == 'y':
            traveller.status = False
            saveRecords(records)
            return 1
    return 0

def main():
    while True:
        print("\n1. Create an account")
        print("2. Show all records")
        print("3. Update details")
        print("4. Delete records")
        print("5. Exit")
        choice = input("Enter choice: ")
        
        if choice == "1":
            createAccount()    
        elif choice == "2":
            showAllRecords()
        elif choice == "3":
            result = updateRecord()
            if result == 1:
                print("Record updated successfully.\n")
            elif result == 0:
                print(MESSAGES["notFound"])
        elif choice == "4":
            result = deleteRecord()
            if result:
                print("Record marked as Inactive.\n")
            else:
                print(MESSAGES["notFound"])
        elif choice == "5":
            print("Exiting program")
            break
        else:
            print("Invalid choice\n")

if __name__ == "__main__":
    main()