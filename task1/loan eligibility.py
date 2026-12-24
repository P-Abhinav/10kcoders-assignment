def eligible_for_loan(age:int,credit_score:int,debt_to_income:float):
    if age>21 and credit_score>650 and debt_to_income<=0.4:
        return "your are eligible to loan"
    else:
        return "your not eligible for loan "
print(eligible_for_loan(22,750,0.4))