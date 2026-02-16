'''A Product Price Management System (PPMS) is a software tool or platform used by
businesses to efficiently manage the pricing of products across different sales channels,
regions, and over time. This system helps businesses to optimize their pricing strategies, track
price changes, and ensure consistency in pricing across various platforms. You need to create
a system to manage product (Horticulture related) prices in a store. Each product will have a
name as the key and the price as the value in a dictionary. The product management system
have functionalities given below:
Requirements:
• Store Products: Create a dictionary to store product (Horticulture related) names as
keys and their prices as values. Store approximately 20 records.
o Example: {'Apple': 1.5, 'Banana': 0.9, 'walnut': 1.2}
• Add a New Product: Implement a function to add a new product and its price to the
dictionary.
• Update Product Price: Implement a function to update the price of an existing
product.
• Delete a Product: Implement a function that removes a product from the dictionary.
• Calculate Total Price: Write a function that calculates the total price of all products
in the dictionary.
• Discount on All Products: Write a function to apply a percentage discount to all
products and print the updated prices.'''
product_prices = {
    'Apple': 150,
    'Banana': 70,
    'Walnut': 1200,
    'Orange': 130,
    'Grapes': 200,
    'Mango': 190,
    'Pineapple': 60,
    'Strawberry': 300,
    'Blueberry': 500,
    'Kiwi': 150,
    'Peach': 190,
    'Plum': 170,
    'Cherry': 500,
    'Watermelon': 50,
    'Papaya': 40,
    'Coconut': 80,
    'CUSTARD APPLE':450 ,
    'LEMON': 50,
    'Avocado': 120,
    'Fig': 200
}
def add_product(name, price):
    product_prices[name] = price
    print(f"Product '{name}' added with price {price}.")
    print("NEW LIST OF ITEMS: ", product_prices)
def update_product_price(name, price):
    if name in product_prices:
        product_prices[name] = price
        print(f"Product '{name}' updated with new price {price}.")
        print("UPDAATED LIST:",product_prices)
    else:
        print(f"Product '{name}' not found.")
def delete_product(name):
    if name in product_prices:
        del product_prices[name]
        print(f"Product '{name}' deleted.")
        print("NEW LIST: ",product_prices)
    else:
        print(f"Product '{name}' not found.")
def calculate_total_price():
    total = sum(product_prices.values())
    print(f"Total price of all products: {total}")
def apply_discount(discount_percentage):
    for name in product_prices:
        original_price = product_prices[name]
        discounted_price = original_price * (1 - discount_percentage / 100)
        product_prices[name] = round(discounted_price, 2)
    print(f"Applied a discount of {discount_percentage}%. Updated prices:")
    for name, price in product_prices.items():
        print(f"{name}: {price}")
add_product('Dragonfruit', 360)
update_product_price('Apple', 160)
delete_product('Banana')
calculate_total_price()
apply_discount(10)
