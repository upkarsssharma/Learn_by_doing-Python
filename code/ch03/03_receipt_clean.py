# Clean Kirana Receipt (underscores make big numbers readable)
shop = "Gupta Kirana Store"
bill_no = 1_042
items = 3
amount = 1_275.50
gst = amount * 0.05
total = amount + gst

print("=" * 34)
print(f"{shop}  #{bill_no}")
print("-" * 34)
print(f"Items  : {items}")
print(f"Amount : Rs {amount:,.2f}")
print(f"GST 5% : Rs {gst:,.2f}")
print(f"Total  : Rs {total:,.2f}")
print("=" * 34)
