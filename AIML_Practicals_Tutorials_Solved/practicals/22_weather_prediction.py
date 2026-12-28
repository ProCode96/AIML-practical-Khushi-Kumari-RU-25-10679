"""Exp 22: Simple probabilistic weather prediction from observations."""
def predict_weather(humidity, temperature):
    if humidity>=80 and temperature<25: return "Rainy",.75
    if humidity>=65: return "Cloudy",.65
    if temperature>=30 and humidity<60: return "Sunny",.8
    return "Partly cloudy",.55
if __name__ == "__main__": print(predict_weather(85,22))
