
# def calculate_total(cart):
#     total_items = 0
#     subtotal_price= 0
#     discount_applied = 0
#     final_price = 0
#     for item in cart:
#         total_items += item["quantity_ordered"]
#         subtotal_price += item["price_per_box"] * item["quantity_ordered"]
#     if total_items > 50:
#         discount_applied = 0.1 * subtotal_price
    
#     final_price = subtotal_price - discount_applied
#     print("Total Item: " + str(total_items) + " Subtotal Price: " + str(subtotal_price) + " Discount: " + str(discount_applied) + " Final Price: " + str(final_price))


# cart_data = [
#     {"product_id": "P001", "name": "Rokok A", "price_per_box": 150000, "quantity_ordered": 20},
#     {"product_id": "P002", "name": "Kopi B", "price_per_box": 50000, "quantity_ordered": 35},
#     {"product_id": "P003", "name": "Snack C", "price_per_box": 30000, "quantity_ordered": 10}
# ]

# total_amount = calculate_total(cart_data)












# product1 = int(input("How many boxes of Rokok A do you want to order?"))
# product2 = int(input("How many boxes of Kopi B do you want to order?"))
# product3 = int(input("How many boxes of Snack C do you want to order?"))

# def calculate_total_input(product1, product2, product3, cart):
#     total_items = 0
#     subtotal_price = 0
#     discount_applied = 0
#     final_price = 0

    
#     total_items = product1 + product2 + product3
#     subtotal_price = product1*cart_data[0]["price_per_box"] + product2*cart_data[1]["price_per_box"] + product3*cart_data[2]["price_per_box"]

#     if total_items > 50:
#         discount_applied = 0.1 * subtotal_price
    
#     final_price = subtotal_price - discount_applied
#     print("Total Item: " + str(total_items) + " Subtotal Price: " + str(subtotal_price) + " Discount: " + str(discount_applied) + " Final Price: " + str(final_price))

# total_amount_input = calculate_total_input(product1, product2, product3, cart_data)




def calculate_total(cart: list[dict]) -> dict:
    total_items = 0
    subtotal_price = 0
    
    for item in cart:
        total_items += item["quantity_ordered"]
        subtotal_price += item["price_per_box"] * item["quantity_ordered"]
        
    discount_applied = 0.1 * subtotal_price if total_items > 50 else 0
    final_price = subtotal_price - discount_applied
    
    # Mengembalikan dictionary sesuai permintaan, bukan print
    return {
        "total_items": total_items,
        "subtotal_price": subtotal_price,
        "discount_applied": discount_applied,
        "final_price": final_price
    }

# --- Mock Data Database ---
inventory_prices = {
    "P001": {"name": "Rokok A", "price": 150000},
    "P002": {"name": "Kopi B", "price": 50000},
    "P003": {"name": "Snack C", "price": 30000}
}

# --- Simulasi Input User / Request Body API ---
# Alih-alih membuat fungsi baru, kita bentuk input menjadi struktur yang sama
try:
    qty_p1 = int(input("How many boxes of Rokok A do you want to order? "))
    qty_p2 = int(input("How many boxes of Kopi B do you want to order? "))
    qty_p3 = int(input("How many boxes of Snack C do you want to order? "))

    dynamic_cart = [
        {"product_id": "P001", "price_per_box": inventory_prices["P001"]["price"], "quantity_ordered": qty_p1},
        {"product_id": "P002", "price_per_box": inventory_prices["P002"]["price"], "quantity_ordered": qty_p2},
        {"product_id": "P003", "price_per_box": inventory_prices["P003"]["price"], "quantity_ordered": qty_p3}
    ]

    # Kita panggil fungsi yang SAMA tanpa perlu membuat fungsi calculate_total_input
    checkout_result = calculate_total(dynamic_cart)
    
    # Cetak hasil dictionary-nya (dalam API ini yang di-return sebagai JSON)
    print(f"Checkout Result: {checkout_result}")

except ValueError:
    print("Error: Harap masukkan angka yang valid.")