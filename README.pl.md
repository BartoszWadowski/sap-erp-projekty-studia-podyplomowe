# SAP ERP · Od zamówienia do rozliczenia płatności w MM i FI

[English](README.md) · [Praca dyplomowa ze zrzutami ekranów](Finalna%20wersja%20pracy%20Bartosz%20Wadowski%20.pdf) · [Wyniki kontroli](findings.csv) · [Macierz kontroli](controls.md)

W ramach studiów podyplomowych na Uniwersytecie WSB Merito we Wrocławiu udokumentowałem proces zakupowy na przykładzie huty. Później przygotowałem osobną symulację kontroli faktur w Pythonie. Dane w plikach CSV są fikcyjne i nie pochodzą z pracy dyplomowej.

## Mapa procesu i przewodnik po PDF

```mermaid
flowchart TD
    A["Dostawca, materiał i rekord informacyjny"] --> B["Zapotrzebowanie · ME51N"]
    B --> C["Zamówienie · ME21N"]
    C --> D["Przyjęcie · MIGO"]
    C --> E["Faktura do zamówienia · MIRO"]
    D --> E
    E --> F["Rozrachunki · FBL1N"]
    G["Faktura bezpośrednio w FI · FB60"] --> F
    F --> H["Płatność ręczna · F-53"]
    H --> I["Sprawdzenie rozliczenia · FBL1N"]
```

| Strony PDF | Co można prześledzić |
| --- | --- |
| 3–21 | Utworzenie dostawcy, materiału i rekordu informacyjnego w XK01, MM01 i ME11 |
| 22–26 | Powiązanie zapotrzebowania z zamówieniem i przyjęciem materiału oraz zmiany danych dostawcy |
| 27–35 | Ustawienia kont księgi głównej, zasilenie konta i przypisanie konta rozrachunkowego |
| 36–41 | Dwie ścieżki księgowania faktury w FB60 i MIRO |
| 42–55 | Przejście od otwartych pozycji dostawcy do rozliczenia płatności |
| 56–61 | Cofnięcie rozliczenia, storno faktury i ponowne rozliczenie w FBRA, MR8M i F-44 |

## Decyzja o skierowaniu faktury do weryfikacji

**P02-10.** Zamówiono 100 sztuk, przyjęto 80, a wcześniejsze faktury obejmują 60. Zostało więc 20 sztuk do rozliczenia. Nowa faktura opiewa na 30 sztuk. Przed akceptacją należy potwierdzić przyjęcie brakujących 10 sztuk lub uzyskać korektę.

**P06-10.** Ilość i cena są prawidłowe, jednak ta sama osoba zmieniła dane dostawcy i zatwierdziła płatność. Wymaga to niezależnego sprawdzenia zmiany. Samo porównanie dokumentów zakupu nie ujawniłoby konfliktu.

**Wynik całej próby.** Siedem sygnałów dotyczy sześciu z ośmiu faktur o łącznej wartości 5 600 zł netto. Pozycja P07-10 przekracza dwa limity, ale jej 750 zł liczy się raz. Kwota pokazuje wartość dokumentów do sprawdzenia. Nie oznacza poniesionej straty.

## Jak odtworzyć wynik

Pobierz repozytorium przez **Code → Download ZIP** i rozpakuj je. W katalogu projektu uruchom poniższe polecenia w Pythonie 3.10 lub nowszym. Wystarczy biblioteka standardowa.

```sh
python review.py
python -m unittest -v
```

Program porównuje [propozycje faktur](invoices.csv) z [rejestrem referencji](posted.csv) i odtwarza [raport](findings.csv). W kopii danych zmień ilość przyjętą dla P02-10 z 80 na 90 i ponów analizę. Przed uruchomieniem testów przywróć dane wyjściowe.

Symulacja obejmuje faktury do zamówień. Działa lokalnie, bez połączenia z SAP. Analizę uprawnień użytkowników przedstawia osobny projekt [SAP Access Review](https://github.com/BartoszWadowski/sap-access-review).

Bartosz Wadowski
