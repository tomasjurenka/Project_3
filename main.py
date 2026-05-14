
"""
main.py: třetí projekt do Engeto Online Python Akademie

Elections Scraper
Scraper výsledků voleb do Poslanecké sněmovny 2017 z webu volby.cz.

author: Tomáš Jurenka
email: jurenka-tomas@seznam.cz
"""

import csv
import sys
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


def get_soup(url: str) -> BeautifulSoup:
    """Stáhne stránku a vrátí BeautifulSoup objekt."""
    response = requests.get(url)
    response.encoding = "utf-8"

    if response.status_code != 200:
        raise ValueError("Stránku se nepodařilo načíst.")

    return BeautifulSoup(response.text, "html.parser")


def check_arguments() -> tuple[str, str]:
    """Zkontroluje argumenty z příkazové řádky."""
    if len(sys.argv) != 3:
        print("Chyba: Zadej 2 argumenty.")
        print("Použití: python main.py <url> <vystupni_soubor.csv>")
        sys.exit()

    url = sys.argv[1]
    output_file = sys.argv[2]

    if "volby.cz/pls/ps2017nss/" not in url:
        print("Chyba: První argument musí být odkaz z volby.cz.")
        sys.exit()

    if not output_file.endswith(".csv"):
        print("Chyba: Druhý argument musí být název CSV souboru.")
        sys.exit()

    return url, output_file


def get_municipalities(url: str) -> list[dict[str, str]]:
    """Získá kódy, názvy a odkazy jednotlivých obcí."""
    soup = get_soup(url)
    municipalities = []

    code_cells = soup.find_all("td", class_="cislo")
    name_cells = soup.find_all("td", class_="overflow_name")

    if not code_cells or not name_cells:
        raise ValueError("Na stránce nebyly nalezeny žádné obce.")

    for code_cell, name_cell in zip(code_cells, name_cells):
        link = code_cell.find("a")

        if link is None:
            continue

        municipality = {
            "code": code_cell.text.strip(),
            "location": name_cell.text.strip(),
            "url": urljoin(url, link["href"]),
        }
        municipalities.append(municipality)

    return municipalities


def clean_number(number: str) -> str:
    """Odstraní mezery z čísla."""
    return number.replace("\xa0", "").replace(" ", "").strip()


def get_basic_results(soup: BeautifulSoup) -> list[str]:
    """Získá počet voličů, obálek a platných hlasů."""
    registered = soup.find("td", headers="sa2").text
    envelopes = soup.find("td", headers="sa3").text
    valid = soup.find("td", headers="sa6").text

    return [
        clean_number(registered),
        clean_number(envelopes),
        clean_number(valid),
    ]


def get_party_names(soup: BeautifulSoup) -> list[str]:
    """Získá názvy kandidujících stran."""
    party_names = []

    for cell in soup.find_all("td", class_="overflow_name"):
        party_names.append(cell.text.strip())

    return party_names


def get_party_votes(soup: BeautifulSoup) -> list[str]:
    """Získá počty hlasů pro jednotlivé strany."""
    votes = []

    for cell in soup.find_all("td", class_="cislo"):
        headers = cell.get("headers")

        if headers is None:
            continue

        if "t1sb3" in headers or "t2sb3" in headers:
            votes.append(clean_number(cell.text))

    return votes


def get_municipality_results(municipality: dict[str, str]) -> list[str]:
    """Získá výsledky jedné konkrétní obce."""
    soup = get_soup(municipality["url"])

    basic_results = get_basic_results(soup)
    party_votes = get_party_votes(soup)

    return [
        municipality["code"],
        municipality["location"],
        *basic_results,
        *party_votes,
    ]


def save_to_csv(
    output_file: str,
    header: list[str],
    rows: list[list[str]],
) -> None:
    """Uloží výsledky do CSV souboru."""
    with open(output_file, mode="w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def main() -> None:
    """Hlavní funkce programu."""
    url, output_file = check_arguments()

    print("Stahuji seznam obcí...")
    municipalities = get_municipalities(url)

    first_soup = get_soup(municipalities[0]["url"])
    party_names = get_party_names(first_soup)

    header = [
        "code",
        "location",
        "registered",
        "envelopes",
        "valid",
        *party_names,
    ]

    rows = []

    for municipality in municipalities:
        print(f"Zpracovávám obec: {municipality['location']}")
        row = get_municipality_results(municipality)
        rows.append(row)

    save_to_csv(output_file, header, rows)

    print(f"Hotovo. Výsledky jsou uložené v souboru: {output_file}")


if __name__ == "__main__":
    main()