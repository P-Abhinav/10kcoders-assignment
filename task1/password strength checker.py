def password_strength(pwd: str):
    upper=0
    lower=0
    digit=0
    special=0
    for ch in pwd:
        if ch.isupper():
            upper=1
        elif ch.islower():
            lower=1
        elif ch.isdigit():
            digit=1
        elif ch in "!@#$%^&*":
            special=1
    type=upper+lower+digit+special
    if len(pwd)>=12 and type==4:
        return "strong"
    elif len(pwd)>=8 and type==3:
        return "medium"
    else:
        return "weak"
print(password_strength("abhi@124"))
