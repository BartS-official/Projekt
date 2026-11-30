from silnik import generuj_ukryty_kod
from ocena import ocen_ruch

pname = "Gra MasterMajnd"
hdl1 = "██ > Poprawne,   ▓▓ > Blisko,   ░░ > Błędne"
dlugosc_kodu = 4


# Wyznaczanie kafelków
def pokaz_wynik(sekret, proba):
    sekret_kopia = list(str(sekret))
    proba_kopia = list(str(proba))
    wynik = ["░░"] * len(sekret_kopia)
    # Poprawne pozycje
    for i in range(len(sekret_kopia)):
        if proba_kopia[i] == sekret_kopia[i]:
            wynik[i] = "██"
            sekret_kopia[i] = None
            proba_kopia[i] = None
    # Cyfry na innych pozycjach
    for i in range(len(proba_kopia)):
        if proba_kopia[i] is not None and proba_kopia[i] in sekret_kopia:
            wynik[i] = "▓▓"
            sekret_kopia[sekret_kopia.index(proba_kopia[i])] = None
    return wynik

# Wyświetlanie interfejsu
def interface(proby, zgadywanie, wynik, komunikat=""):
    hdl2 = f"ilosc prob: {proby}"
    hdl3 = f"aktualne zgadywanie: {zgadywanie}"
    hdl4 = " ".join(wynik)
    pkl = "| Zgadles / zgaduj dalej |"
    szerokosc = max(
        len(pkl), len(pname) + 2, len(hdl1) + 2,
        len(hdl2) + 2, len(hdl3) + 2,
        len(hdl4) + 2, len(komunikat) + 2
    )
    btl = "=" * szerokosc
    def linia(tekst):
        return "|" + tekst.center(szerokosc - 2) + "|"
    upl = pname.center(szerokosc, "=")
    print("\n" + upl)
    print(linia(hdl1))
    print(btl)
    print(linia(hdl2))
    print(linia(hdl3))
    print(linia(hdl4))
    if komunikat:
        print(btl)
        print(linia(komunikat))
    print(btl)

# Pobieranie ruchu gracza
def get_user_input():
    while True:
        zgadywanie = input("\nPodaj kod (exit = wyjscie): ").strip()
        if zgadywanie.lower() == "exit":
            return None
        if not zgadywanie.isdigit():
            print("! Kod moze zawierac tylko cyfry !")
            continue
        if len(zgadywanie) != dlugosc_kodu:
            print(f"! Kod musi miec {dlugosc_kodu} cyfry !")
            continue
        return zgadywanie

# Główna obsługa gry
def main():
    proby = 0
    zgadywanie = "-" * dlugosc_kodu
    wynik = ["░░"] * dlugosc_kodu
    goal = str(generuj_ukryty_kod(dlugosc_kodu))
    interface(proby, zgadywanie, wynik, "Rozpocznij zgadywanie!")
    while True:
        zgadywanie = get_user_input()
        if zgadywanie is None:
            print("\nZakonczono gre!")
            break
        proby += 1
        ocena = ocen_ruch(goal, zgadywanie)
        wynik = pokaz_wynik(goal, zgadywanie)
        interface(proby, zgadywanie, wynik)
        # Sprawdzenie wygranej
        if ocena[0] == dlugosc_kodu:
            print("\nGRATULACJE! ZGADLES KOD!")
            print(f"Liczba prob: {proby}")
            break

if __name__ == "__main__":
    main()
