store_name = "Gupta Kirana"  # global

def show_local():
    store_name = "Local Mart"  # local copy only
    item = "Chai"
    print("Inside:", store_name, "|", item)

def update_tax():
    tax = 12
    return tax

show_local()
print("Outside:", store_name)
print("Returned tax:", update_tax())
