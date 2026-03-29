# Write down steps each with a statement/ code examples on how to create functions that can calculate someone’s Net pay after tax.

def calculate_tax(gross_pay, tax_rate):
    tax = gross_pay * tax_rate
    return tax

def calculate_net_pay(gross_pay, tax_rate):
    tax = calculate_tax(gross_pay, tax_rate)
    net_pay = gross_pay - tax
    return net_pay

def calculate_net_pay_with_deductions(gross_pay, tax_rate, deductions):
    tax = calculate_tax(gross_pay, tax_rate)
    net_pay = gross_pay - (tax + deductions)
    return net_pay

gross_salary = 25000000
tax_rate = 0.2   # 20%
deductions = 12000000

net = calculate_net_pay_with_deductions(gross_salary, tax_rate, deductions)
print("Net Pay:", net)


integer_net = int(net)

print(integer_net)  # Output: 5
