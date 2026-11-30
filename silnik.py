import random

def generuj_ukryty_kod(dlugosc_kodu):
    return "".join(
        str(random.randint(0, 9))
        for _ in range(dlugosc_kodu)
    )
