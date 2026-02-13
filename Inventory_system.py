#Management System

inventory = {}


def add_item(item, price, stock):
    # Check if item Exist
    if item in inventory:
        print(f"Error: Item '{item}' already exists.")
        return
    try:
        inventory[item] = {"price" : float(price), "stock" : int(stock)}
        print (f"Item '{item}' added successfully.")
    except ValueError:
        print("Error: Price and stock must be numeric.")
    
def update_stock(item, quantity):
     # Check if item does NOT Exist in Inventory
    if item not in inventory:
        print(f"Error: Item '{item}' not found.")
        return
    try:    
        # Adding to quantity
        new_stock = inventory[item]["stock"] + int(quantity)

        # Check for negativ quantity
        if new_stock < 0 : 
            print(f"Error: Insufficient stock for '{item}'.")
        else:    
            inventory[item]["stock"] = new_stock
            print(f"Stock for '{item}' updated successfully.")
    
    except ValueError:
        print("Error: Quantity must be an integer.")

def check_availability(item):
    if item not in inventory:
        return(f"Item not found")
    else:
        return inventory[item]['stock']

def sales_report(sales):
    total_revenue = 0
    for item, quantity in sales.items():
        if item not in inventory:
            print(f"Error: Item '{item}' not found.")
    
        # Check for negativ quantity
        elif inventory[item]["stock"] < quantity: 
            print(f"Error: Insufficient stock for '{item}'.")
        
        else:
            # Price from inventory
            price = inventory[item]["price"]
            total_revenue += quantity * price
            # Update inventory 
            inventory[item]["stock"] -= quantity
    return (f"Total revenue: ${total_revenue:.2f}")
         
        
# Test input"
add_item("Apple", 0.5, 50)
add_item("Banana", 0.2, 60)
sales = {"Apple": 30, "Banana": 20, "Orange": 10}  # Orange should print an error
print(sales_report(sales))  # Should output: 19.0
print(inventory)