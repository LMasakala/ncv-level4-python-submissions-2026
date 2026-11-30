def amount_due(facility_code, hours):
    """
    Determines the hourly rate based on the facility code, 
    calculates the amount due before VAT, and returns it.
    """
    # Using if/elif to determine the rate based on the provided table
    if facility_code == "squa":
        rate = 13.00
    elif facility_code == "swim":
        rate = 12.00
    elif facility_code == "gym":
        rate = 11.00
    elif facility_code == "wei":
        rate = 8.00
    else:
        # Fallback in case of an invalid code, though instructions say assume valid
        rate = 0.00 
        
    amount_before_vat = rate * hours
    return amount_before_vat

def final_amount_due(amount):
    """
    Receives the amount before VAT, adds 14% VAT, 
    and returns the final amount payable.
    """
    vat_rate = 0.14
    vat_amount = amount * vat_rate
    total_amount = amount + vat_amount
    return total_amount

def display(name, final_amount):
    """
    Displays the customer's name and the final amount payable 
    with a prefix 'R' and two decimal places.
    """
    # Using an f-string to format the output to two decimal places (:.2f)
    print(f"\nCustomer Name: {name}")
    print(f"Final Amount Payable: R{final_amount:.2f}")

def process_payment():
    """
    Handles the main logic: prompts user, calls calculation functions, 
    and calls the display function.
    """
    # Prompt for inputs
    customer_name = input("Enter customer's name: ")
    facility_code = input("Enter facility code (squa, swim, gym, wei): ").lower() # .lower() helps with case sensitivity
    hours_input = input("Enter number of hours: ")
    
    # Convert hours to float
    hours = float(hours_input)
    
    # Call amount_due() and store the value
    pre_vat_amount = amount_due(facility_code, hours)
    
    # Pass value to final_amount_due() and store the value
    total_payable = final_amount_due(pre_vat_amount)
    
    # Call display()
    display(customer_name, total_payable)

# Call process_payment() to start the program
if __name__ == "__main__":
    process_payment()