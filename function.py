# Functions Define
def sum(a, b): # Parameter
    print(a + b)

sum(10, 20) #Call Function

def calc_gst(price): # Arugument
    new_price = price + price * 0.18
    return new_price

print("New price with GST for 100:", calc_gst(100))
print("New price with GST for 200:", calc_gst(200))