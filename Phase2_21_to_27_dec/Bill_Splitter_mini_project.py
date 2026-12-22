# #Bill Splitter 
# bill = float(input("Enter the Bill amount $:"))
# tip = float(input("Enter the tip(%) you wish to:"))
# ppl = int(input("Enter the number of people "))

# tip_in_value = (tip / 100) * bill
# total_bill_tip = bill + tip_in_value
# #countro = int(total_bill_tip / ppl) before exception handling with zero divison
# each_pay = 0
# #after exception handling with zero divison
# if ppl <= 0:
#     #each-pay = total_bill_tip (before correction)
#     print("There must be atleat 1 member")
# else:
#     each_pay = int(total_bill_tip/ppl)
    

# print(f"The Amount in without the tip is $:{bill}")
# print(f"the tip in value will be ${tip_in_value}")
# print(f"the total amount after the tip value is added $:{total_bill_tip}")
# print(f"the countro of each person will be $:{each_pay}")

#--------------- correction and formating ---------------------

#Bill Splitter 
bill = float(input("Enter the Bill amount $:"))
tip = float(input("Enter the tip(%) you wish to:"))
ppl = int(input("Enter the number of people "))

tip_in_value = bill * tip /100
total_bill_tip = bill + tip_in_value

print(f"The Amount in without the tip is $:{bill}")
print(f"the tip({tip:g}%) in value will be {tip_in_value}")
print(f"the total amount after the tip will be $:{total_bill_tip}")

if ppl <=0:
    print("Number of people must be atleat 1.")
else:
    each_pays=total_bill_tip/ppl
    print(f"Each person pays:{each_pays:.2f}")
