def get_item():
    name = input("Enter the item name:-")
    price = float(input("Enter the price:-"))
    quantity = int(input("enter the quantity:-"))
    return name,price,quantity

def calculate_total(price,quantity):
    return price * quantity

def print_bill(name,price,quantity,total):
    print("\n-------SHOPING BILL-----------")
    print("Item name:",name)
    print("Item price:",price) 
    print("Item quantity:",quantity)
    print("Total",total)
    print("---------------------------------")

def main():
     name,price,quantity=get_item()
     total = calculate_total(price,quantity)
     print_bill(name,price,quantity,total)   

main()         

















