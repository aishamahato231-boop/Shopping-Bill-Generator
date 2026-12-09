# Shopping Bill Generator

# ---------- Fixed values ----------
DISCOUNT_LIMIT = 1000
DISCOUNT_PERCENT = 10
TAX_PERCENT = 5

# ---------- List of products (each product is a dictionary) ----------
products = [
    {"name": "Rice (1 kg)", "price": 60},
    {"name": "Wheat Flour (1 kg)", "price": 45},
    {"name": "Sugar (1 kg)", "price": 50},
    {"name": "Milk (1 litre)", "price": 55},
    {"name": "Cooking Oil (1 litre)", "price": 150},
    {"name": "Tea Packet", "price": 120},
    {"name": "Biscuits Packet", "price": 30},
]

# ---------- Empty cart ----------
cart = []


# ---------- Function 1: show all products ----------
def show_products():
    print("\n----- AVAILABLE PRODUCTS -----")
    number = 1
    for item in products:
        print(number, ".", item["name"], "- Rs.", item["price"])
        number = number + 1


# ---------- Function 2: get a valid product number ----------
def get_product_number():
    while True:
        choice = input("Enter product number: ")
        if choice.isdigit():
            choice = int(choice)
            if choice >= 1 and choice <= len(products):
                return choice
        print("Invalid product number. Please try again.")


# ---------- Function 3: get a valid quantity ----------
def get_quantity():
    while True:
        qty = input("Enter quantity: ")
        if qty.isdigit():
            qty = int(qty)
            if qty > 0:
                return qty
        print("Invalid quantity. Enter a whole number greater than 0.")


# ---------- Function 4: print the final bill ----------
def print_bill():
    subtotal = 0

    print("\n==================================================")
    print("                  SHOPPING BILL")
    print("==================================================")
    print("Product | Quantity | Price | Amount")
    print("--------------------------------------------------")

    for item in cart:
        print(item["name"], "|", item["quantity"], "|", item["price"], "|", item["amount"])
        subtotal = subtotal + item["amount"]

    # discount
    discount = 0
    if subtotal >= DISCOUNT_LIMIT:
        discount = subtotal * DISCOUNT_PERCENT / 100

    # tax is calculated on the amount after discount
    amount_after_discount = subtotal - discount
    tax = amount_after_discount * TAX_PERCENT / 100

    # final amount
    final_amount = amount_after_discount + tax

    print("--------------------------------------------------")
    print("Subtotal              : Rs.", round(subtotal, 2))
    print("Discount (10%)        : Rs.", round(discount, 2))
    print("Amount after discount : Rs.", round(amount_after_discount, 2))
    print("Tax (5%)              : Rs.", round(tax, 2))
    print("==================================================")
    print("FINAL AMOUNT          : Rs.", round(final_amount, 2))
    print("==================================================")
    print("Thank you for shopping with us!")


# ---------- Main program ----------
print("WELCOME TO THE SHOPPING BILL GENERATOR")

while True:
    show_products()

    product_number = get_product_number()
    quantity = get_quantity()

    selected = products[product_number - 1]
    amount = selected["price"] * quantity

    # add the item to the cart
    item = {
        "name": selected["name"],
        "price": selected["price"],
        "quantity": quantity,
        "amount": amount,
    }
    cart.append(item)
    print("Added:", quantity, "x", selected["name"], "= Rs.", amount)

    more = input("Do you want to add more products? (yes/no): ")
    if more.lower() != "yes":
        break

print_bill()
