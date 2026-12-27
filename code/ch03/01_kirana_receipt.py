# Smart Kirana Store Receipt
shop_name = "Gupta Kirana Store"   # str
item_name = "Basmati Rice (5 kg)"  # str
qty = 2                            # int
price = 425.50                     # float
paid = True                        # bool
coupon = None                      # NoneType

subtotal = qty * price
print(shop_name)
print(item_name, "x", qty, "= Rs", subtotal)
print("Paid:", paid, "| Coupon:", coupon)
