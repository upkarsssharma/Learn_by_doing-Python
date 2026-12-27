from mytoolkit import add_gst, split_amount

bill = add_gst(1200, rate=18)
print("With 18% GST:", bill)
print("Split by 3  :", split_amount(bill, 3))
