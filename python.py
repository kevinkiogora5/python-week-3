def calculate_discount(price, discount_percent):
    """
    Calculate final price after discount.
    - price: original item price
    - discount_percent: discount percentage (e.g., 20 for 20%)
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        # No discount applied if less than 20%
        return price


# --- Main Program ---
# Prompt user for inputs
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(price, discount_percent)

    # Print result
    if discount_percent >= 20:
        print(f"Final price after {discount_percent}% discount: {final_price:.2f}")
    else:
        print(f"No discount applied. Final price: {final_price:.2f}")

except ValueError:
    print("Invalid input. Please enter numbers only.")
