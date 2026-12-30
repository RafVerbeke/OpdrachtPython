import csv
import os
from datetime import datetime
from settings import EXPORT_DIR
from data_layer.categorie_repository import (
    get_all_categories,
    get_categorie_by_id,
    add_categorie,
)
from data_layer.abonnement_repository import (
    get_all_abonnementen,
    get_abonnementen_by_categorie,
    get_abonnement_by_id,
    add_abonnement,
    update_maandprijs,
    set_actief_status,
    delete_abonnement,
)


def haal_alle_categorieen():
    return get_all_categories()


def haal_categorie_namen_dict():
    categorieen = get_all_categories()
    return {cat.id: cat.naam for cat in categorieen}


def voeg_categorie_toe(naam):
    naam = naam.strip()
    if not naam:
        return None
    return add_categorie(naam)


def haal_alle_abonnementen():
    return get_all_abonnementen()


def haal_abonnementen_per_categorie(categorie_id):
    return get_abonnementen_by_categorie(categorie_id)


def voeg_abonnement_toe(naam, maandprijs, betaaldag, categorie_id):
    naam = naam.strip()
    if not naam or maandprijs < 0 or betaaldag < 1 or betaaldag > 31:
        return None
    if get_categorie_by_id(categorie_id) is None:
        return None
    return add_abonnement(naam, maandprijs, betaaldag, categorie_id)


def wijzig_maandprijs(abonnement_id, nieuwe_prijs):
    if nieuwe_prijs < 0:
        return False
    if get_abonnement_by_id(abonnement_id) is None:
        return False
    return update_maandprijs(abonnement_id, nieuwe_prijs)


def wijzig_actief_status(abonnement_id, actief):
    if actief not in (0, 1):
        return False
    if get_abonnement_by_id(abonnement_id) is None:
        return False
    return set_actief_status(abonnement_id, actief)


def verwijder_abonnement(abonnement_id):
    if get_abonnement_by_id(abonnement_id) is None:
        return False
    return delete_abonnement(abonnement_id)


def bereken_totalen(abonnementen):
    maandtotaal = sum(abo.maandprijs for abo in abonnementen if abo.actief == 1)
    jaartotaal = maandtotaal * 12
    return maandtotaal, jaartotaal


def exporteer_naar_csv():
    abonnementen = get_all_abonnementen()
    categorie_namen = haal_categorie_namen_dict()

    try:
        os.makedirs(EXPORT_DIR, exist_ok=True)
        tijdstip = datetime.now().strftime("%Y-%m-%d_%H%M%S")
        bestandsnaam = f"abonnementen_{tijdstip}.csv"
        pad = os.path.join(EXPORT_DIR, bestandsnaam)

        with open(pad, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(["ID", "Naam", "Categorie", "Maandprijs", "Betaaldag", "Status"])

            for abo in abonnementen:
                cat_naam = categorie_namen.get(abo.categorie_id, "Onbekend")
                status = "Actief" if abo.actief == 1 else "Opgezegd"
                writer.writerow([
                    abo.id,
                    abo.naam,
                    cat_naam,
                    f"{abo.maandprijs:.2f}",
                    abo.betaaldag,
                    status,
                ])

        return pad
    except OSError as e:
        print(f"Fout bij exporteren naar CSV: {e}")
        return None
