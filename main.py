def calc_power(u: float, i: float) -> float:
    return u * i


if __name__ == "__main__":
    voltage = 220.0
    current = 5.0
    res = calc_power(voltage, current)
    print(f"Power: {res:.2f} W")
