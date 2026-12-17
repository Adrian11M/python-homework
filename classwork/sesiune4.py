def celsius_to_fahrenheit(celsius):
    return celsius *9/5+32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32 ) *5 /9


def convert(value: int, unit: str= "C"):
    if (unit == "C"):
        return celsius_to_fahrenheit(value)

    elif unit == "F":
        return  fahrenheit_to_celsius(value)

    raise ValueError("Incorect")



print(f" 0 C: {celsius_to_fahrenheit(0):.1f} F")
print(f" 32 F: {fahrenheit_to_celsius(32):.2f} C")
print(convert(0,"B"))

