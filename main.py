#this is the main file that will run the functions and will contain the function calling and operations
# imports:= 

from menu import menusection
from order import orders
from new_customer import new_customer
from bill_splitor import bill_splitor
from bill import bill_generator


# list of operations:=
while True:
    lis_of_opreations = {1 : "Menu",
                        2 : "Order Something",
                        3 : "New Customer",
                        4 : "Bill",
                        5 : "Bill Splitor",
                        6 : "Exit"}
    for i in lis_of_opreations.items():
        print(i)
    n = int(input("Enter the operation to be done: "))
    if n == 1:
        menusection()
    elif n == 2:
        orders()
    elif n == 3:
        new_customer()
    elif n == 4:
        bill_generator()
    elif n == 5:
        bill_splitor()
    else:
        break