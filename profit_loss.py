buying_price=float(input("Enter the buying price:"))
selling_price=float(input("Enter the selling price:"))
if (selling_price>buying_price):
    profit=selling_price-buying_price
    print(f"Total profit is: {profit}")
else:
    print("There is no profit.")