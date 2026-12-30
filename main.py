from data_layer.database import maak_tabellen
from ui_layer.menu import start_menu


def main():
    maak_tabellen()
    start_menu()


if __name__ == "__main__":
    main()
