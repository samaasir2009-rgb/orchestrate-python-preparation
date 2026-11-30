
products = [
    {
        "name": "Laptop",
        "price": 45000,
        "quantity": 5
    },
    {
        "name": "Keyboard",
        "price": 7800,
        "quantity": 6
    },
    {
        "name": "Mouse",
        "price": 800,
        "quantity": 12
    },
    {
        "name": "Loud speaker",
        "price": 14000,
        "quantity": 1
    }
]

# Add a product
name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter product quantity: "))

new_product = {
    "name": name,
    "price": price,
    "quantity": quantity
}

products.append(new_product)

print("\nProduct added successfully!")

# Display inventory
print("\n------- INVENTORY -------")

for product in products:
    print("Name:", product["name"])
    print("Price:", product["price"])
    print("Quantity:", product["quantity"])
    print("-------------------------")

# Search product
search_name = input("\nEnter product name to search: ")

found = False

for product in products:
    if product["name"].lower() == search_name.lower():
        print("Product found!")
        print("Name:", product["name"])
        print("Price:", product["price"])
        print("Quantity:", product["quantity"])
        found = True
        break

if not found:
    print("Product not found!")

# Update quantity
update_name = input("\nEnter product name to update: ")

found = False

for product in products:
    if product["name"].lower() == update_name.lower():
        new_quantity = int(input("Enter new quantity: "))
        product["quantity"] = new_quantity
        print("Quantity updated successfully!")
        found = True
        break

if not found:
    print("Product not found!")



    
delete_name = input("Enter product name to delete: ")

found = False

for product in products:
    if product["name"].lower() == delete_name.lower():
        products.remove(product)
        print("Product deleted successfully!")
        found = True
        break

if not found:
    print("Product not found!")