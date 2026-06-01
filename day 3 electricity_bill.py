name = input("Customer name: ")
units = int(input("Units consumed: "))


if units <= 100:
    original_bill = units * 2

elif units <= 200:
    original_bill = (100 * 2) + ((units - 100) * 4)

elif units > 200:
    original_bill = (100 * 2) + (100 * 4) + ((units - 200) * 6)


if original_bill > 1000:
    surcharge = 0.10 * original_bill 
    total_bill = original_bill + surcharge
else:
    surcharge = 0
    total_bill = surcharge + original_bill


print(f"""===== ELECTRICITY BILL =====
Customer : {name}
Units    : {units}
Bill     : ₹ {original_bill}
Surcharge: ₹ {surcharge}
Total    : ₹ {total_bill}
============================""")