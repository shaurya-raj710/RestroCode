#  this file will contain the order ka data untill the loop is terminated
from menu import menusection
def orders():
    table_number, selection = menusection()
    print(f"Current orders are:")
    print(f"|Table Number  |Item Name    |")
    print(f"|{table_number}|{selection}  |")