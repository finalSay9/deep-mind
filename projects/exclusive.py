from datetime import date


borrowers = []
loans = []
repayments = []


def generate_id(prefix, records):
    return f"{prefix} {len(records) + 1:03d}"


def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))
            if value > 0:
                return value
            print("error: enter a number greater than zero")

        except ValueError:
            print("enter a valid integer")



def get_non_empty_input(message):
    #keep asking until the user enters non empty value
    value = input(message).strip()
    if value:
        return value
    
    print("error: this field cannot be empty")


def format_money(amount):
    return f"MWK {amount:,.2f}"



def find_borrower(borrower_id):
    for borrower in borrowers:
        if borrower['id'] == borrower_id:
            return borrower

        
    return None


def find_loan(loan_id):
    for loan in loans:
        if loan['id'] == loan_id:
            return loan


    return None


def register_borrower():
    print("\n=====Register Borrower=====")
    name = get_non_empty_input(input("enter your name: "))
    phone = get_non_empty_input(input("enter your phone: "))
    income = get_positive_integer(input("enter your monthly income: "))
    

