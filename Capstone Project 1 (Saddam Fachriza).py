gasoline = [{"product" : "Shell Super", "quality" : "RON 92", "price" : 13000, "stock" : 500},
            {"product" : "Shell V-power", "quality" : "RON 95", "price" : 14000, "stock" : 300},
            {"product" : "Shell V-power Nitro+", "quality" : "RON 98","price" : 14500, "stock" : 400,}]

motorcycle_oil = [{"product" : "Shell Advance HX5", "quality" : "15w40 API SL Mineral", "price" : 40000, "stock" : 300},
                  {"product" : "Shell Advance HX7", "quality" : "10w40 API SM Semi Synthetic", "price" : 65000, "stock" : 500},
                  {"product" : "Shell Advance Ultra", "quality" : "5w40 API SN Full Synthetic", "price" : 140000, "stock" : 300,}]

car_oil = [{"product" : "Shell Helix HX6", "quality" : "10w40 API SP Full Synthetic", "price" : 350000, "stock" : 500,},
           {"product" : "Shell Helix HX7 Plus", "quality" : "5w40 API SN Full Synthetic", "price" : 400000, "stock" : 350,},
           {"product" : "Shell Helix Ultra", "quality" : "5w40 API SP Full Synthetic", "price" : 500000, "stock" : 200,}]

list_category = ["Gasoline","Motorcycle Oil", "Car Oil"]
cat_product = {0:gasoline, 1:motorcycle_oil, 2:car_oil}

shoppingCart = []
from tabulate import tabulate
    

def all_product():
    table = []
    print(" ")
    for category in cat_product:
        products = cat_product[category]
        for i in range(len(products)):
            p = products[i]
            table.append([i+1, p["product"], p["quality"], p["price"], p["stock"]])
    print(tabulate(table, headers=["Index", "Product", "Quality", "Price", "Stock"], tablefmt="simple_outline", colalign=("center", "left", "left", "right", "right")))

def category():
    table = []
    for i in range(len(list_category)):
        cat = list_category[i]
        table.append([i+1, cat])
    print("List of Product Categories")
    print(tabulate(table, headers=["Index No", "Category"], tablefmt="simple_outline", colalign=("center", "left")))

def product_index():
    if choose_Index not in cat_product.keys() :
        print("Invalid Product Category Index")
        return
    else:
        l_Product = cat_product[choose_Index]
        table = []
        print(" ")
        for i in range(len(l_Product)):
            p = l_Product[i]
            table.append([i+1, p["product"], p["quality"], p["price"], p["stock"]])
        print(f"List of {list_category[choose_Index]} Product")
        print(tabulate(table, headers=["Index", "Product", "Quality", "Price", "Stock"], tablefmt="simple_outline", colalign=("center", "left", "left", "right", "right")))

def search_product():
    keyword = input("Search Product Name: ").title()
    table = []
    for i in range(len(cat_product.items())):
        products = cat_product[i]
        if keyword in products[i]["product"]:
            table.append([i+1, products[i]["product"], products[i]["quality"], products[i]["price"], products[i]["stock"]])
            print(" ")
            print(f"{products[i]["product"]} is in {list_category[i]}")
            print(tabulate(table, headers=["Index", "Product", "Quality", "Price", "Stock"], tablefmt="simple_outline", colalign=("center", "left", "left", "right", "right")))
        else:
            break
           
def add_product():
    productBrand=input(f"Please Enter {list_category[choose_Index]} Product Name : ").title()
    for i in range(len(cat_product[choose_Index])):
        if cat_product[choose_Index][i]["product"] == productBrand:
            print("Action failed. This product already exists.")
            break
        else :
            continue
    productQuality=input((f"Please enter {list_category[choose_Index]} quality : ").title())
    productPrice=int(input(f"Please enter {list_category[choose_Index]} price : "))
    productStock=int(input(f"Please enter {list_category[choose_Index]} stock : "))
    confirm=input(("Are you sure to add this product? (yes/no): ").title()).lower()
    if (confirm == "yes") :
        add_Product = cat_product[choose_Index]
        add_Product.append({"product":productBrand, "quality":productQuality, "price":productPrice, "stock":productStock})
        product_index()
        print((f"{productBrand} has been added successfully.").title())
        print(" ")
    else :
        print("the action is cancelled")

def delete():
    selectProduct=int(input("Please Enter Product Index You Want to Delete: "))-1
    confirm=input(("Are you sure to delete this product? (yes/no): ").title()).lower()
    if confirm == "yes" :
        del_Product = cat_product[choose_Index]
        print(" ")
        print((f"{del_Product[selectProduct]["product"]} has been delete successfully.").title())
        del del_Product[selectProduct]
        product_index()
        print(" ")
    else :
        print("the action is cancelled")

def name_update():
    selectProduct=int(input("Please Enter Product Index You Want to Edit : "))-1
    productEdit=input("Please Enter New Product Name : ").title()
    for i in range(len(cat_product[choose_Index])):
        if cat_product[choose_Index][i]["product"] == productEdit:
            print("Action failed. This product already exists.")
            break
        else :
            continue
    confirm=input(("Are you sure to update this product? (yes/no): ").title()).lower()
    update_product = cat_product[choose_Index]
    if confirm == "yes":
        update_product[selectProduct]["product"]=productEdit
        print(f"{update_product[selectProduct]["product"]} has been updated successfully.")
        product_index()
    elif confirm != "yes":
            print("the action is cancelled")
    else :
        print("That index doesn’t exist. Please select a number from the available options.")

def quality_update():
    selectProduct=int(input("Please Enter Product Index You Want to Edit : "))-1
    qualityEdit=input("Please Enter New Product Quality : ").title()
    confirm=input(("Are you sure to update this product? (yes/no): ").title()).lower()
    update_product = cat_product[choose_Index]
    if confirm == "yes":
        update_product[selectProduct]["quality"]=qualityEdit
        print(f"{update_product[selectProduct]["product"]} has been updated successfully.")
        product_index()
    elif confirm != "yes":
            print("the action is cancelled")
    else :
        print("That index doesn’t exist. Please select a number from the available options.")

def stock_update():
    selectProduct=int(input("Please Enter Product Index You Want to Edit : "))-1
    productStock=int(input("Please enter New Stock : "))
    confirm=input(("Are you sure to update this product? (yes/no): ").title()).lower()
    update_product = cat_product[choose_Index]
    if confirm == "yes":
        update_product[selectProduct]["stock"]=productStock
        print(f"{update_product[selectProduct]["product"]} has been updated successfully.")
        product_index()
    elif confirm != "yes":
            print("the action is cancelled")
    else :
        print("That index doesn’t exist. Please select a number from the available options.")

def price_update():
    selectProduct=int(input("Please Enter Product Index You Want to Edit : "))-1
    productPrice=int(input("Please enter new Price : "))
    confirm=input(("Are you sure to update this product? (yes/no): ").title()).lower()
    update_product = cat_product[choose_Index]
    if confirm == "yes":
        update_product[selectProduct]["price"]=productPrice
        print(f"{update_product[selectProduct]["product"]} has been updated successfully.")
        product_index()
    elif confirm != "yes":
            print("the action is cancelled")
    else :
        print("That index doesn’t exist. Please select a number from the available options.")

def cart():
    table = []
    for item in shoppingCart:
        table.append([item["Product"], item["Quality"], item["Qty"], item["Total"]])
    print("Shopping Cart")
    print(tabulate(table, headers=["Product", "Quality", "QTY", "Total"], tablefmt="simple_outline", colalign=("left", "left", "center", "right")))
    print(" ")

def payment():
    while True :
        amount = int(input("Enter the amount of money: "))
        if amount < total :
            print(f"Sorry, Transaction invalid. The amount you entered is less than {total - amount}.")
            print(" ")
            continue
        elif amount == total:
            print("Thank you, your transaction was successful.")
            print(" ")
            break
        else:
            print(f"Thank you, your transaction was successful. Your change is {amount - total}.")
            print(" ")
            break

while True :
    print(" ")
    welcome_Index = input('''Welcome to Shell Indonesia
Main Menu :
1. Show Product 
2. Add Product
3. Delete Product
4. Update Product
5. Purchase Product
6. Exit Program
Select Menu Number : ''')
    print(" ")

    if welcome_Index == "1": ## Showing Product List (READ)
        while True:
            index_Menu = int(input('''Show product :
1. Show All Product
2. Show Product by Category
3. Seach Product
4. Back to Main Menu
        
Please Enter Menu Number : '''))-1
            if index_Menu == 0:
                all_product()
            elif index_Menu == 1:
                category()
                choose_Index = int(input("Please Enter Product Category Index : "))-1
                product_index()
            elif index_Menu == 2:
                search_product()
            elif index_Menu == 3 :
                break
            else :
                print("That menu doesn’t exist. Please select a number from the available options.")
                print(" ")
                continue

    elif welcome_Index == "2": ## Add Product
        while True :
            index_Menu = int(input('''Add product :
1. Add Product
2. Back to Main Menu
        
Please Enter Menu Number : '''))-1
            if index_Menu == 0 :
                category()
                choose_Index = int(input("Please Enter Product Category Index : "))-1
                product_index()
                add_product()
            elif index_Menu == 1:
                break
            else :
                print("That menu doesn’t exist. Please select a number from the available options.")
                print(" ")
                continue
    
    elif welcome_Index == "3": ## Delete Product
        while True :
            index_Menu = int(input('''Delete Product :
1. Delete product
2. Back to Main Menu
                                   
Please Enter Menu Number : '''))-1
            if index_Menu == 0 :
                category()
                choose_Index = int(input("Please Enter Product Category Index You Want to Delete : "))-1
                product_index()
                delete()
            elif index_Menu == 1 :
                break
            else :
                print("That menu doesn’t exist. Please select a number from the available options.")
                print(" ")
                continue
    
    elif welcome_Index == "4": ## Update Product
        while True :
            index_Menu = int(input('''Update Product :
1. Update Product Name
2. Update Product Quality
3. Update Product Price
4. Update Product Stock
5. Back to Main Menu
                                   
Please Enter Menu Number : '''))-1
            if index_Menu == 0 :
                category()
                choose_Index = int(input("Please Enter Product Category Index You Want To Edit : "))-1
                product_index()
                name_update()
                print(" ")
            elif index_Menu == 1 :
                category()
                choose_Index = int(input("Please Enter Product Category Index You Want To Edit : "))-1
                product_index()
                quality_update()
                print(" ")
            elif index_Menu == 2 :
                category()
                choose_Index = int(input("Please Enter Product Category Index You Want To Edit : "))-1
                product_index()
                price_update()
                print(" ")
            elif index_Menu == 3 :
                category()
                choose_Index = int(input("Please Enter Product Category Index You Want To Edit : "))-1
                product_index()
                stock_update()
                print(" ")
            elif index_Menu == 4 :
                break
            else :
                print("That menu doesn’t exist. Please select a number from the available options.")
                print(" ")
                continue

    elif welcome_Index == "5": ## Buy Product
        category()
        choose_Index = int(input("Please Enter Product Category  You Want to Buy : "))-1
        product_index()
        while True :
            selectProduct=int(input("Please Enter Product Index You Want to Buy : "))-1
            if selectProduct not in cat_product.keys():
                print(" ")
                print("Invalid Product Index")
                print(" ")
                break
            else :
                qtyProduct = int(input("Enter the quantity you want to purchase : "))
                print(" ")
            cart_product = cat_product[choose_Index][selectProduct]
            if qtyProduct > cart_product["stock"]:
                print(f"Sorry, stock is not enough!, Remaining stock: {cart_product["stock"]}")
            else:
                cart_product["stock"]-=qtyProduct
                shoppingCart.append({"Product":cart_product["product"], "Quality":cart_product["quality"], "Qty":qtyProduct, "Total":qtyProduct*cart_product["price"]})
            cart()
            cheker = input(("Do you want to buy another product? (yes/no) :").title()).lower()
            if cheker == "yes":
                category()
                choose_Index = int(input("Please Enter Product Category  You Want to Buy : "))-1
                product_index()
                print(" ")
                continue
            else :
                cart()
                total=0
                for i in range(len(shoppingCart)):
                    total=total+shoppingCart[i]["Total"]
                print(f"Purchasing success! Total price : {total}")
                print(" ")
                break
        payment()
                
    elif welcome_Index == "6": ## Exit Program
        print(" ")
        print("Thank you for using Shell Indonesia program, Have a wonderful day!")
        print(" ")
        break
    else :
        print("That menu doesn’t exist. Please select a number from the available options.")