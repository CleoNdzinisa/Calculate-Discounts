def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    Applies discount only if discount_percent is 20% or higher.
    """
    if discount_percent >= 20:
        discount_amount = (price * discount_percent) / 100
        final_price = price - discount_amount
        return final_price
    else:
        return price

def main():
    try:
        # Prompt user for input
        price = float(input("Enter the original price of the item: "))
        discount_percent = float(input("Enter the discount percentage: "))
        
        # Calculate final price
        final_price = calculate_discount(price, discount_percent)
        
        # Display the result
        if discount_percent >= 20:
            print(f"Discount applied! Final price: ${final_price:.2f}")
        else:
            print(f"No discount applied. Final price: ${final_price:.2f}")
    except ValueError:
        print("Invalid input. Please enter numeric values.")

if __name__ == "__main__":
    main()