import random

def generate_minutes():
    """
    Generates and returns a random integer between 30 and 180, inclusive.
    """
    return random.randint(30, 180)

def calc_amount(machine_type, minutes):
    """
    Calculates the amount before VAT based on machine type and minutes used.
    """
    # Define the rates for each machine type
    if machine_type == 'A':
        initial_cost = 50.00
        hourly_rate = 30.00
    elif machine_type == 'B':
        initial_cost = 62.50
        hourly_rate = 36.25
    elif machine_type == 'C':
        initial_cost = 74.87
        hourly_rate = 40.50
    else:
        # Default or error handling (though the prompt says assume valid input)
        initial_cost = 0.0
        hourly_rate = 0.0

    # Convert minutes to fractional hours
    hours_used = minutes / 60.0

    # Calculate amount
    amount = initial_cost + (hourly_rate * hours_used)
    return amount

def calc_total_amount(amount):
    """
    Calculates the VAT (14%) and the total payable amount.
    """
    vat_amount = amount * 0.14
    total_payable = amount + vat_amount
    return vat_amount, total_payable

def display_summary(payments):
    """
    Calculates and displays the summary statistics for all customers.
    """
    if not payments:
        print("No payments to display.")
        return

    num_customers = len(payments)
    combined_amount = sum(payments)
    average_payment = combined_amount / num_customers
    highest_payment = max(payments)
    lowest_payment = min(payments)

    print("\n--- Daily Summary ---")
    print(f"Number of customers processed: {num_customers}")
    print(f"Combined amount payable:      R {combined_amount:.2f}")
    print(f"Average payment per customer: R {average_payment:.2f}")
    print(f"Highest payment:              R {highest_payment:.2f}")
    print(f"Lowest payment:               R {lowest_payment:.2f}")
    print("---------------------\n")

def process_payments():
    """
    Main function to handle the processing of customer payments.
    """
    payments = []
    
    try:
        num_customers = int(input("Enter the number of customers to process: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    for i in range(num_customers):
        print(f"\n--- Customer {i+1} ---")
        name = input("Enter customer's name: ")
        machine_type = input("Enter machine type (A, B, or C): ").upper()
        
        # 1. Call generate_minutes()
        minutes = generate_minutes()
        
        # 2. Call calc_amount()
        amount_before_vat = calc_amount(machine_type, minutes)
        
        # 3. Call calc_total_amount()
        vat_amount, total_payable = calc_total_amount(amount_before_vat)
        
        # Append total payable to list
        payments.append(total_payable)
        
        # Display invoice
        print("\n--- Invoice ---")
        print(f"Customer Name:  {name}")
        print(f"Machine Type:   {machine_type}")
        print(f"Minutes Used:   {minutes}")
        print(f"Amount (excl VAT): R {amount_before_vat:.2f}")
        print(f"VAT (14%):         R {vat_amount:.2f}")
        print(f"Total Payable:     R {total_payable:.2f}")
        print("---------------")

    # After processing all customers, display summary
    display_summary(payments)

# Call process_payments() to start the program
if __name__ == "__main__":
    process_payments()