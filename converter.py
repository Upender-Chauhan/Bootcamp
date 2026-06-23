def meter_to_millimeter(meters):
    return meters * 1000

def millimeter_to_meter(mm):
    return mm / 1000

def gram_to_milligram(grams):
    return grams * 1000

def milligram_to_gram(mg):
    return mg / 1000

meters = float(input("meter: "))
print(meters, "meters =", meter_to_millimeter(meters), "millimeters")

mm = float(input("Millimeters : "))
print(mm, "millimeters =", millimeter_to_meter(mm), "meters")

grams = float(input("Grams: "))
print(grams, "grams =", gram_to_milligram(grams), "milligrams")

mg = float(input("Milligrams : "))
print(mg, "milligrams =", milligram_to_gram(mg), "grams") ,978