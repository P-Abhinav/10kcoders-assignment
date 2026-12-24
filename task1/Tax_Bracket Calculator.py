def tax_bracket(income:float):
    if income<30000:
        return "Low"
    elif income>=30000 and income<100000:
        return "Medium"
    else:
        return "High"
print(tax_bracket(20000))