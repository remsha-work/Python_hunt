# bank and simple intrest calculations
loan_amt = int(input("enter the amount you have taken a loan($):"))
rate = float(input("enter the amount of rate(%) of interest:"))
years = int(input("enter the duration (years):"))

'''
Formula = P*R*T/ 100
'''
interest = (loan_amt*rate*years)/100
total = loan_amt + interest
print(f"based on the claculation the interest amount will be {interest}")
print(f"The amount you have to pay back to bank with interest is {total:.2f}")
