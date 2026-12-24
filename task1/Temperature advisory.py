def weather_advice(temp: float):
    if temp<=0:
        return "wear a coat"
    elif temp>0 and temp<=15:
        return "light jacket"
    elif temp<15 and temp>25:
        return "T-shirt"
    elif temp>25:
        return "stay hyderated"
    else:
        return "stay home stay safe"
print(weather_advice(30))
