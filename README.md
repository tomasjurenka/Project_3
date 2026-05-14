# Elections Scraper

Tento projekt slouží ke stažení výsledků voleb do Poslanecké sněmovny 2017 z webu volby.cz.

Program stáhne výsledky pro všechny obce vybraného územního celku a uloží je do CSV souboru.

## Autor

Tomáš Jurenka  
jurenka-tomas@seznam.cz

## Instalace knihoven

Nejdříve je vhodné vytvořit virtuální prostředí:

```bash
python -m venv venv
```

Aktivace virtuálního prostředí ve Windows:

```bash
venv\Scripts\activate
```

Instalace potřebných knihoven:

```bash
pip install -r requirements.txt
```

## Spuštění programu

Program se spouští pomocí dvou argumentů:

```bash
python main.py <odkaz_na_uzemni_celek> <nazev_vystupniho_souboru.csv>
```

Příklad spuštění pro Prostějov:

```bash
python main.py "https://volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=12&xnumnuts=7103" vysledky_prostejov.csv
```

## Výstup

Výstupem je CSV soubor, který obsahuje:

- kód obce,
- název obce,
- počet voličů v seznamu,
- počet vydaných obálek,
- počet platných hlasů,
- hlasy pro jednotlivé kandidující strany.

Ukázka výstupu:

```csv
code,location,registered,envelopes,valid,Občanská demokratická strana,Řád národa - Vlastenecká unie,...
506761,Alojzov,205,145,144,29,0,...
589268,Bedihošť,834,527,524,51,0,...
```