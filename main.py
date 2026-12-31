def calc_power(u: float, i: float) -> float:
    return u * i


def calc_energy(p: float, hours: float) -> float:
    return (p * hours) / 1000


if __name__ == "__main__":
    voltage = 220.0
    current = 5.0
    res = calc_power(voltage, current)
    print(f"[INFO] Результат вычисления мощности: {res:.2f} Вт")

    hours = 3.0
    energy = calc_energy(res, hours)
    print(f"Energy: {energy:.2f} kWh")
