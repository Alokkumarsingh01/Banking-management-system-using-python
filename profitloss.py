cost_price = int (input("enter cost price:"))
sale_price = int (input("enter the sale price:"))


if sale_price > cost_price:
    profit = sale_price - cost_price
    print("this is profit", profit)

elif sale_price < cost_price :
    loss = cost_price - sale_price    
    print("this is loss",loss)
    

else:  
    print("no profit and no loss")


