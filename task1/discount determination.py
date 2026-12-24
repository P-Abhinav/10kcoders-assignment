def apply_discount(purchase_total: float, is_member: bool):
    if is_member is True and purchase_total>200:
        return "you got 20% discount and your total bill",purchase_total*80/100
    elif is_member is False and purchase_total>200:
        return "you got 10% discount and your total bill",purchase_total*90/100
    elif is_member is True and purchase_total<200:
        return "you got 5% discount and your total bill",purchase_total*95/100
    else:
        return "no discount",purchase_total
print(apply_discount(150,False))
