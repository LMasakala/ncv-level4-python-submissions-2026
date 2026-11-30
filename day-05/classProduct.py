class Product:
    VAT_RATE = 0.15

    def __init__(self, code, name, price, quantity):
        self.code = code
        self.name = name
        self.quantity = quantity

        if price < 0:
            raise ValueError("Price cannot be negative.")

        self.price = price

    def __str__(self):
        return f"{self.code} - {self.name}: R{self.price:.2f} {self.quantity}"

    def calc_vat(self):
        return self.price * self.VAT_RATE

    def price_including_vat(self):
        return self.price + self.calc_vat()

    def apply_discount(self, percentage):
        discount = self.price * percentage / 100
        return self.price - discount
    
    def update_quantity(self, new_quantity):
        if new_quantity < 0:
             print("Invalid quantity.")
        else:
            self.quantity = new_quantity
            print ("Quantity updated successfully.")

def main():
    # Create two Product objects
    product1 = Product("P001", "Keyboard", 450.00, 3)
    product2 = Product("P002", "Mouse", 250.00, 4)

    # Display product information
    print(product1)
    print(product2)

    # Calculate and display VAT
    print("VAT:", product1.calc_vat())

    # Display price including VAT
    print("Price including VAT:",
          product1.price_including_vat())

    # Apply a 10% discount
    print("Price after 10% discount:",
          product1.apply_discount(10))


# Run the main program
if __name__ == "__main__":
    main()