products = [
    {"name": "Laptop", "price": 700000},
    {"name": "Mobile", "price": 20000},
    {"name": "Tablet", "price": 10000},
    {"name": "Headphones", "price": 2000}
]

# Range
min_price = int(input("Enter minimum price: "))
max_price = int(input("Enter maximum price: "))             

#Filter
filtered = [p for p in products if min_price <= p["price"] <= max_price]

#sort by price
sorted_products = sorted(filtered, key=lambda x: x["price"])

#display
for p in sorted_products:
    print(p["name"], "-", p["price"])