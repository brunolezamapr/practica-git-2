
def celsius_a_fahrenheit(c: float) -> float:
    return (c * 9 / 5) + 32

def celsius_a_kelvin(c:float) -> float:
    return c + 273.15

def celsius_a_rankine(c:float) -> float:

    return (c * 273.15) * 9 / 5


if __name__ == "__main__":
    print("25°C en Fahrenheit:", celsius_a_fahrenheit(25))
    print("25°C en Kelvin:", celsius_a_kelvin(25))