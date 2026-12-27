def calc_gst(amount, rate=5):
    return amount * rate / 100

def calc_total(amount, rate=5):
    tax = calc_gst(amount, rate)
    return amount + tax

def greet():
    print("Namaste! Chai ready hai.")

greet()
print("Bill 1000 @ 5% GST :", calc_total(1000))
print("Bill 2000 @ 18% GST:", calc_total(2000, 18))
