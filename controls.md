# Control matrix · Macierz kontroli

[English overview](README.md) · [Opis po polsku](README.pl.md) · [Results](findings.csv)

These are proposed controls for the simulation. Owners are illustrative. The review runs before payment release on a prepared snapshot.

| Flag | Risk and test | Proposed owner | Evidence before closure |
| --- | --- | --- | --- |
| PO | Overbilling. Prior quantity plus current quantity exceeds the order. | Purchasing | Approved amendment or corrected invoice |
| GR | Unsupported delivery. Cumulative billing exceeds net receipts. | Warehouse | Dated receipt and reversal history or correction |
| PRICE | Unit price differs in either direction. | Purchasing | Approved pricing terms and updated documents |
| DUP | Vendor and invoice reference recur in the batch or posted register. | Accounts payable | Source invoice, posting and reversal status |
| SOD1 | Buyer and receiver are the same person. | Procurement lead | Independent physical receipt verification |
| SOD2 | Supplier data editor also approved payment. | Treasury | Change log, independent callback and second review |

## Interpreting the results

The three-way match uses prejoined order, goods receipt and invoice values. Each row represents one proposed single-line invoice per PO line. Quantities use the same unit. Prices are net PLN per unit with zero tolerance. The sample uses whole quantities and prices to two decimal places. Credits, tax, exchange rates and direct FI invoices are outside scope.

The snapshot supplies previously billed units separately from the posted reference list. The latter is a duplicate lookup only. References and vendor IDs are trimmed and uppercased. Actor IDs must already be canonical person identifiers. Both SoD checks compare actual actors in the scenario. Neither calculates SAP role entitlements.

**REVIEW** requires an investigation. **CLEAR** means only that these rules raised no exception. An independent reviewer should retain evidence, document a decision and repeat the check on a new snapshot. A historical conflict remains part of the record even after independent review.

## Jak czytać raport

| Kod | Co sprawdzić i kto powinien to zrobić |
| --- | --- |
| PO | Zakupy porównują sumę ilości z faktur z zatwierdzonym zamówieniem. |
| GR | Magazyn potwierdza ilość przyjętą po uwzględnieniu korekt. |
| PRICE | Zakupy potwierdzają każdą różnicę w cenie jednostkowej netto. |
| DUP | Księgowość sprawdza powtórzoną referencję u tego samego dostawcy oraz ewentualne storno. |
| SOD1 | Kierownik zakupów zleca niezależne sprawdzenie dostawy przyjętej przez kupującego. |
| SOD2 | Zespół płatności sprawdza historię zmian i niezależnie potwierdza dane dostawcy. |

Każdy wiersz to jedna faktura do jednej pozycji zamówienia. Kolumna `prior_qty` zawiera ilość z wcześniejszych faktur, a `received` łączne przyjęcia netto. Plik `posted.csv` służy wyłącznie do wykrywania duplikatów. Model zakłada wspólną jednostkę, ceny netto w PLN i zerową tolerancję. Pomija podatki, przeliczenia walut i faktury korygujące.

Reguły rozdziału obowiązków porównują identyfikatory osób wykonujących czynności. Nie odczytują ról z SAP. Wynik CLEAR nie stanowi zgody na płatność. Po wyjaśnieniu wyjątku należy zachować dowody, decyzję i wynik ponownego sprawdzenia.
