from service_layer.abonnement_service import (
    haal_alle_categorieen,
    haal_categorie_namen_dict,
    voeg_categorie_toe,
    haal_alle_abonnementen,
    haal_abonnementen_per_categorie,
    voeg_abonnement_toe,
    wijzig_maandprijs,
    wijzig_actief_status,
    verwijder_abonnement,
    bereken_totalen,
    exporteer_naar_csv,
)


def vraag_int(boodschap):
    while True:
        try:
            return int(input(boodschap))
        except ValueError:
            print("Geef een geldig geheel getal in.")


def vraag_float(boodschap):
    while True:
        tekst = input(boodschap).replace(",", ".")
        try:
            return float(tekst)
        except ValueError:
            print("Geef een geldig bedrag in (bv. 10.99).")


def toon_categorieen():
    categorieen = haal_alle_categorieen()
    if not categorieen:
        print("\nEr zijn nog geen categorieën.")
        return []

    print("\nBeschikbare categorieën:")
    for cat in categorieen:
        print(f"  [{cat.id}] {cat.naam}")
    return categorieen


def toon_abonnementen(abonnementen):
    if not abonnementen:
        print("\nGeen abonnementen gevonden.")
        return

    categorie_namen = haal_categorie_namen_dict()
    print()
    print(f"{'ID':<4} {'Naam':<20} {'Categorie':<15} {'Prijs/mnd':>10} {'Dag':>5}  {'Status':<10}")
    print("-" * 70)

    for abo in abonnementen:
        cat_naam = categorie_namen.get(abo.categorie_id, "Onbekend")
        status = "Actief" if abo.actief == 1 else "Opgezegd"
        print(
            f"{abo.id:<4} {abo.naam:<20} {cat_naam:<15} "
            f"€{abo.maandprijs:>8.2f} {abo.betaaldag:>5}  {status:<10}"
        )

    maandtotaal, jaartotaal = bereken_totalen(abonnementen)
    print("-" * 70)
    print(f"Totaal actieve abonnementen: €{maandtotaal:.2f}/maand (€{jaartotaal:.2f}/jaar)")


def actie_filter_op_categorie():
    categorieen = toon_categorieen()
    if not categorieen:
        return
    cat_id = vraag_int("Kies het ID van de categorie: ")
    abonnementen = haal_abonnementen_per_categorie(cat_id)
    toon_abonnementen(abonnementen)


def actie_nieuwe_categorie():
    naam = input("Naam van de nieuwe categorie: ").strip()
    nieuw_id = voeg_categorie_toe(naam)
    if nieuw_id:
        print(f"Categorie '{naam}' toegevoegd (ID: {nieuw_id}).")
    else:
        print("Kon categorie niet toevoegen (naam leeg of bestaat al).")


def actie_nieuw_abonnement():
    categorieen = toon_categorieen()
    if not categorieen:
        print("Maak eerst een categorie aan via het menu.")
        return

    cat_id = vraag_int("Kies het categorie-ID: ")
    naam = input("Naam van het abonnement: ").strip()
    prijs = vraag_float("Maandprijs (€): ")
    betaaldag = vraag_int("Betaaldag van de maand (1-31): ")

    nieuw_id = voeg_abonnement_toe(naam, prijs, betaaldag, cat_id)
    if nieuw_id:
        print(f"Abonnement '{naam}' toegevoegd (ID: {nieuw_id}).")
    else:
        print("Kon abonnement niet toevoegen. Controleer je invoer en categorie-ID.")


def actie_prijs_wijzigen():
    toon_abonnementen(haal_alle_abonnementen())
    abo_id = vraag_int("\nID van het abonnement om te wijzigen: ")
    nieuwe_prijs = vraag_float("Nieuwe maandprijs (€): ")

    if wijzig_maandprijs(abo_id, nieuwe_prijs):
        print("Maandprijs succesvol aangepast.")
    else:
        print("Kon maandprijs niet aanpassen. Controleer het ID en de prijs.")


def actie_status_wijzigen():
    toon_abonnementen(haal_alle_abonnementen())
    abo_id = vraag_int("\nID van het abonnement: ")
    keuze = input("Wil je dit abonnement (1) activeren of (0) opzeggen? ").strip()

    if keuze not in ("0", "1"):
        print("Ongeldige keuze.")
        return

    if wijzig_actief_status(abo_id, int(keuze)):
        print("Status succesvol aangepast.")
    else:
        print("Kon status niet aanpassen. Controleer het ID.")


def actie_verwijderen():
    toon_abonnementen(haal_alle_abonnementen())
    abo_id = vraag_int("\nID van het abonnement om te verwijderen: ")
    bevestig = input("Weet je het zeker? (j/n): ").strip().lower()

    if bevestig == "j":
        if verwijder_abonnement(abo_id):
            print("Abonnement verwijderd.")
        else:
            print("Kon abonnement niet verwijderen. Controleer het ID.")
    else:
        print("Verwijderen geannuleerd.")


def actie_exporteer_csv():
    pad = exporteer_naar_csv()
    if pad:
        print(f"CSV-rapport opgeslagen in: {pad}")
    else:
        print("Het exporteren naar CSV is mislukt.")


def start_menu():
    while True:
        print("\n=== ABONNEMENTEN TRACKER ===")
        print("1. Alle abonnementen tonen")
        print("2. Abonnementen filteren per categorie")
        print("3. Nieuw abonnement toevoegen")
        print("4. Nieuwe categorie toevoegen")
        print("5. Maandprijs wijzigen")
        print("6. Abonnement opzeggen / heractiveren")
        print("7. Abonnement verwijderen")
        print("8. Exporteer overzicht naar CSV")
        print("0. Afsluiten")

        keuze = input("\nMaak een keuze: ").strip()

        if keuze == "1":
            toon_abonnementen(haal_alle_abonnementen())
        elif keuze == "2":
            actie_filter_op_categorie()
        elif keuze == "3":
            actie_nieuw_abonnement()
        elif keuze == "4":
            actie_nieuwe_categorie()
        elif keuze == "5":
            actie_prijs_wijzigen()
        elif keuze == "6":
            actie_status_wijzigen()
        elif keuze == "7":
            actie_verwijderen()
        elif keuze == "8":
            actie_exporteer_csv()
        elif keuze == "0":
            print("Tot ziens!")
            break
        else:
            print("Ongeldige keuze, probeer opnieuw.")
