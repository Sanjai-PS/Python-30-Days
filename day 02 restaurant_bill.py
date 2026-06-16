c_name = input("Customer Name:")
food_price = float(input("Food Total (in ₹):"))
GST = food_price * 0.18
total_price = food_price + GST
people = int(input("Number of people:"))
share = total_price / people

print(f"""===== BILL SUMMARY =====
Customer  :    {c_name} 
Food      :  ₹ {food_price}
GST (18%) :  ₹ {GST}
Total     :  ₹ {total_price}
Per person:  ₹ {share}
========================""")