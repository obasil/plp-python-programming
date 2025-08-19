def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        price = int(price - (price * discount_percent * 0.01))
    return price

final_price = calculate_discount(int(input("Enter the price: ")), int(input("Enter the discount percent (0 - 100): ")))

print(final_price)