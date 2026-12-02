# also take table number for that matter
def menusection():
    menu_items = {"item_1" : {"item_name" : "Veg Burger", "item_price" : 99},
                  "item_2" : {"item_name" : "Cheese Burger", "item_price" : 149},
                  "item_3" : {"item_name" : "Margharita Pizza", "item_price" : 199},
                  "item_4" : {"item_name" : "Farmhouse Pizza", "item_price" : 299},
                  "item_5" : {"item_name" : "Panner Sandwich", "item_price" : 129},
                  "item_6" : {"item_name" : "Veg Sandwich", "item_price" : 89},
                  "item_7" : {"item_name" : "White Sauce Pasta", "item_price" : 179},
                  "item_8" : {"item_name" : "Red Sauce Pasta", "item_price" : 169},
                  "item_9" : {"item_name" : "French Fires", "item_price" : 79},
                  "item_10" : {"item_name" : "Masala Dosa", "item_price" : 99},
                  "item_11" : {"item_name" : "Veg Biryani", "item_price" : 159},
                  "item_12" : {"item_name" : "Paneer Biryani", "item_price" : 199},
                  "item_13" : {"item_name" : "Cold Coffee", "item_price" : 99},
                  "item_14" : {"item_name" : "Oreo Shake", "item_price" : 129},
                  "item_15" : {"item_name" : "Chocolate Brownie", "item_price" : 119}
                  }

    for key,values in menu_items.items():
        print("-----------------------------------------------------------------------")
        print(f"@{key}")
        for keys,values in values.items():
            print(f"--> {keys} : {values}")

    print("Enter Your Selection: ")
    selection = []
    while True:
        ask = str(input("Do you want to order Smth (y/n)?"))
        if ask == "y":
            n = (input("Enter Item Number(expected - item_number, number is changing): "))
            if n in menu_items.keys():
                selection.append(n)
            else:
                print("Your Selection was Unavailable.")
        else:
            break

    table_nu = int(input("Enter Your table number: "))
    selection_dict = {}
    for i in selection:
        item_det = menu_items[i]
        selection_dict[i] = item_det

    return (selection_dict, table_nu)