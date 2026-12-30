\# Abonnementen Tracker



Een kleine CLI-applicatie in Python om mijn maandelijkse abonnementen bij te houden in een SQLite-database. Ik heb dit gemaakt omdat ik zelf het overzicht kwijt was over wat er elke maand wordt afgeschreven voor streaming, software, sport, enz.



\## Wat kan de app?

\- Alle abonnementen bekijken in een tabel met het totaal per maand en per jaar

\- Filteren op categorie

\- Nieuwe categorieën en abonnementen toevoegen

\- De maandprijs aanpassen, een abonnement opzeggen/heractiveren of verwijderen

\- Alles exporteren naar een CSV-bestand



\## Opbouw

\- `domain/`: `Categorie` en `Abonnement` (dataklassen)

\- `data\_layer/`: SQLite-connectie, tabellen aanmaken en queries

\- `service\_layer/`: logica, totalen berekenen en CSV-export

\- `ui\_layer/`: het terminalmenu

\- `main.py`: startpunt van het programma



De database (`sqlite3`) heeft twee tabellen: `categorie` en `abonnement`.



\## Installeren en starten



1\. Clone de repo en ga naar de map:

&#x20;  ```bash

&#x20;  git clone <url-van-de-repository>

&#x20;  cd abonnementen-tracker

&#x20;  ```



2\. Maak een virtual environment aan en activeer ze (Windows):

&#x20;  ```bat

&#x20;  python -m venv .venv

&#x20;  .venv\\Scripts\\activate.bat

&#x20;  ```



3\. Installeer de requirements:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```



4\. Maak een `settings.py` aan (kopieer `settings.example.py`) en zet daarin het pad naar de database en de exportmap:

&#x20;  ```python

&#x20;  DB\_PATH = "voorbeeld\_abonnementen.db"

&#x20;  EXPORT\_DIR = "exports"

&#x20;  ```

&#x20;  Met `voorbeeld\_abonnementen.db` start je met testdata. Kies je een nieuwe bestandsnaam (bv. `abonnementen.db`), dan worden de tabellen vanzelf aangemaakt.



5\. Start de applicatie:

&#x20;  ```bash

&#x20;  python main.py

&#x20;  ```



