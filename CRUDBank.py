# #CRUD operations for bank domain

import os
import pickle 

FILENAME = "bankAccountRecords.dat"

MESSAGES = {
    "notFound": "Account number not found.\n",
    "noRecords": "No records found.\n"
}

class Customer:
    def __init__(self, accountNumber, name, balance, status=True):
        self.accountNumber = accountNumber
        self.name = name
        self.balance = balance
        self.status = status

def loadRecords():
    if os.path.exists(FILENAME):
        with open(FILENAME, "rb") as record:
            return pickle.load(record)
    return []

def saveRecords(records):
    with open(FILENAME, "wb") as file:
        pickle.dump(records, file)

def findCustomer():
    accountNumber = input("Enter account number: ")
    records = loadRecords()
    for customer in records:
        if customer.accountNumber == accountNumber:
            return customer, records
    return None, records

def createAccount():
    accountNumber = input("Enter Account Number: ")
    name = input("Enter Customer Name: ")
    balance = int(input("Enter Balance: "))
    customer = Customer(accountNumber, name, balance)
    
    records = loadRecords()
    records.append(customer)
    saveRecords(records)

def showAllRecords():
    records = loadRecords()
    if not records:
        print(MESSAGES["noRecords"])
        return
    for i, customer in enumerate(records, 1):
        print(f"Customer {i} details:")
        print(f"Account Number: {customer.accountNumber}")
        print(f"Customer Name: {customer.name}")
        print(f"Balance: {customer.balance}")
        print(f"Status: {'Active' if customer.status else 'Inactive'}\n")

def updateRecord():
    customer, records = findCustomer()
    if customer:
        customer.name = input("Enter new name of the customer: ")
        saveRecords(records)
        return 1
    return 0

def deleteRecord():
    customer, records = findCustomer()
    if customer:
        choice = input("Enter y or n to delete the account: ")
        if choice.lower() == 'y':
            customer.status = False
            saveRecords(records)
            return 1
    return 0

def main():
    while True:
        print("1. Open an Account")
        print("2. Show All Records")
        print("3. Update Record")
        print("4. Delete Record")
        print("5. Exit")
        choice = input("Enter your option: ")

        if choice == "1":
            createAccount()
            print("Record saved sucessfully.\n")
        elif choice == "2":
            showAllRecords()
        elif choice == "3":
            result = updateRecord()
            if(result):
                print("Record updated.\n")
            else:
                print(MESSAGES["notFound"])
        elif choice == "4":
            result = deleteRecord()
            if(result):
                print("Account deleted.\n")
            else:
                print(MESSAGES["notFound"])
        elif choice == "5":
            print("Exiting program")
            break
        else:
            print("Enter valid choice.\n")

if __name__ == "__main__":
    main()
