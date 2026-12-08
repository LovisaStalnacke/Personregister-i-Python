# Personregister i Python

Ett konsolbaserat Python-program för att hantera, söka och analysera ett personregister med hjälp av listor och dictionaries. Projektet är utvecklat som ett slutprojekt med fokus på datastrukturer, felhantering, testning och GDPR-reflektion.

## Funktioner

* **Sökning (`sök_person`):** Sök efter personer via namn, ålder eller stad. Sökningen är skiftlägesokänslig (hanterar både små och stora bokstäver).
* **Lägg till person (`add_person`):** Registrerar en ny person med namn, ålder och stad. Innehåller inbyggd felhantering (`try-except`) som säkerställer att åldern matas in som ett heltal.
* **Radera person (`radera_person`):** Tar bort en person ur registret. Kräver att hela namnet skrivs in för att förhindra oavsiktlig radering.
* **Lista alla (`visa_alla`):** Skriver ut samtliga registrerade personer i terminalen.
* **Statistik (`medel_ålder` & `längst_namn`):** Beräknar och visar medelåldern i registret samt filtrerar fram personer med namn längre än 5 bokstäver.

## Kom igång

### Förutsättningar
* Python 3.x installerat på din dator.

### Installation och körning
1. Klona ner detta repository:
   ```bash
   https://github.com/LovisaStalnacke/Personregister-i-Python.git
   ```
2. Kör programmet i terminalen:
   ```bash
   PersonregisterPython.py
   ```

## Testning

Programmet har verifierats med fem manuella testfall för att säkerställa stabilitet och god användarupplevelse:
1. **Lyckad sökning:** Verifierar att befintlig person hittas och skrivs ut korrekt.
2. **Sökning utan träff:** Säkerställer ett tydligt felmeddelande när sökordet saknas.
3. **Skiftlägesokänslig sökning:** Bekräftar att sökning med enbart gemener (t.ex. `"siv"`) matchar `"Siv"`.
4. **Validering vid inmatning:** Testar att programmet fångar upp textsträngar i åldersfältet och ber användaren försöka igen.
5. **Radering:** Kontrollerar att en person tas bort och att den uppdaterade listan stämmer.

## Reflektion kring etik och GDPR

I ett skarpt system med verkliga personuppgifter hade koden behövt anpassas för att följa dataskyddsförordningen (GDPR):
* **Åtkomstkontroll:** Funktionen `visa_alla()` bör tas bort eller begränsas med behörighetskontroll så att obehöriga inte kan se hela registret.
* **Transparens & ändamål:** Användare måste informeras om varför uppgifterna samlas in, hur de behandlas samt hur länge de lagras.

## Författare
**Lovisa Stålnacke**
