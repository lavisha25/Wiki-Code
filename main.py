# Product data: (Product ID, Price, Stock Quantity)

products: list[tuple[str, float, int]] = [  # notice the type hinted variables
    ("p001", 150.00, 5),
    ("p002", 200.00, 0),
    ("p003", 50.50, 10),
    ("p004", 99.99, 3),   # input is a string, not a float (CORRECTION: it is a float in the data, so no change is needed)
    ("p005", 300.00, 0),
    ("p006", 75.00, -1),    # how would you handle this? (CORRECTION: we now handle this with a check)
]


def process_stock(product_list: list[tuple[str, float, int]]) -> tuple[float, list[str]]:
    total_value = 0.0
    out_of_stock_items = []

    for product in product_list:
        # Calculate the value of each product in stock
        # We now check for invalid stock quantity before calculation
        product_id, price, stock_quantity = product

        # Check for out of stock items
        # Corrected logic to include zero and negative stock
        if stock_quantity <= 0:
            out_of_stock_items.append(product_id)   # corrected logic to include zero and negative stock
        else:
            stock_value = price * stock_quantity
            total_value += stock_value  # total stock value calculation

    return (total_value, out_of_stock_items) #more than two items returned so changed to tuple

stock_value, low_stock = process_stock(products)

print(f"Total value of all stock: {stock_value:.2f}")
print(f"Out of stock products: {low_stock}")