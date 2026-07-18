
products={
    "1":{"name":"Rice","Price":80,"Stock":100},
    "2":{"name":"Potato","Price":20,"Stock":100},
    "3":{"name":"Onion","Price":50,"Stock":100},
    "4":{"name":"Garlic","Price":200,"Stock":50},
    "5":{"name":"Ginger","Price":400,"Stock":20}
}

customer_cart=[]
Unique_item=set()
 
print("Welcome TO Our Shop")

while(True):
    print("1.Show The Product")
    print("2.Cart Add The Product")
    print("3.Shopping Cart And Bill")
    print("4.Exit")
    

    choice=int(input("Enter Your choice: "))

    if choice==1:
        print("products:")
        for serial,info in products.items():
            print(f"Serial no.{serial} Name:{info['name']} price{info['Price']} Quantity{info['Stock']}")
    
    elif choice==2:
        serial=input("Enter The Product Serial No. ")
        if serial in products:
            quantity=int(input("Enter The Quantity:"))

            available_stock=products[serial]['Stock']    

            if available_stock>=quantity:
                p_name=products[serial]['name']
                p_price=products[serial]['Price']
                q_price=p_price*quantity
    

                customer_cart.append({"Product name:": p_name, "Price:":p_price, "Quantity:":quantity})    
                Unique_item.add(serial)
                products[serial]['Stock']=products[serial]['Stock']-quantity
                print("Item Added to Cart")
            else: print("Not Enough Stock")
        else:
            print("Invalid Serial Number")    

    elif choice==3:
        if len(customer_cart)==0:
            print("Empty Cart,  Please Add Item in Cart ")

        else:
            total_bill=0
            quantity_price=0
            print("Your Shopping Cart")
            for item in customer_cart:
                item_bill=item['Price:']*item['Quantity:']
                total_bill=total_bill+item_bill
                print(f"Product Name: {item['Product name:']} | Quantity: {item['Quantity:']} |Price: {item['Price:']}| Item total price:{item_bill}" )        
            print("Total Bill: ",total_bill)
    elif choice==4:
        print("Thank You For Shopping With Us")
        break

    else: print("INVALID CHOICE")    