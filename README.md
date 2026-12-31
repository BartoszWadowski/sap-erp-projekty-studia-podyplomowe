# SAP ERP · Procure-to-pay controls in MM and FI

[Po polsku](README.pl.md) · [Original thesis, 61 pages (PL)](Finalna%20wersja%20pracy%20Bartosz%20Wadowski%20.pdf) · [Review results](findings.csv) · [Control matrix](controls.md)

**Can an invoice for 30 units pass when the warehouse received 80?** In case P02-10, 60 units have already been invoiced. Only 20 remain available. The reviewer needs evidence for the other 10 before accepting the invoice.

This portfolio combines my SAP ERP postgraduate work at WSB Merito University in Wrocław with a separate Python control simulation. The thesis documents a steelworks purchasing scenario in SAP. The simulation uses fictional PLN invoices and person IDs independent of the thesis.

## Follow the documents through SAP

```mermaid
flowchart TD
    A["Vendor, material and purchasing data"] --> B["Requisition · ME51N"]
    B --> C["Purchase order · ME21N"]
    C --> D["Goods receipt · MIGO"]
    C --> E["PO invoice · MIRO"]
    D --> E
    E --> F["Vendor items · FBL1N"]
    G["Direct FI invoice · FB60"] --> F
    F --> H["Manual payment · F-53"]
    H --> I["Verify clearing · FBL1N"]
```

| PDF pages | Worked example | Review question |
| --- | --- | --- |
| 3–21 | XK01, MM01, ME11 | Which vendor and material records support the purchase? |
| 22–26 | ME51N, ME21N, MIGO, XK02 | Can the receipt be traced to the order? |
| 27–35 | FS00, FB50 and vendor accounts | Which accounts support the postings? |
| 36–41 | FB60 and MIRO | Which invoice has a purchase order reference? |
| 42–55 | FBL1N, F-53 and clearing | Which items were settled by the payment? |
| 56–61 | FBRA, MR8M and F-44 | Can the reviewer trace the reset, reversal and subsequent clearing? |

The diagram summarises the two posting paths. The page ranges refer to the PDF viewer. The Python checks apply only to the PO-based path.

## Invoice review · synthetic snapshot

**6 of 8 proposals require review, totalling PLN 5,600 net.** Seven flags affect six invoices. P07-10 exceeds both ordered and received quantities, so its PLN 750 counts once. The total is the value of flagged invoices, not a loss estimate.

| Example | Finding | Next step |
| --- | --- | --- |
| P02-10 | Cumulative billing exceeds receipts by 10 units. | Confirm another receipt or request a correction. |
| P04-10 vs P08-10 | Both reference A04. Only V2 has a prior posting with that reference. | Compare V2's original invoice and ledger entry. |
| P06-10 | One person edited supplier details and approved payment. | Obtain independent confirmation and inspect the change log. |

[Input snapshot](invoices.csv) · [Prior invoice references](posted.csv) · [Review code](review.py) · [Tests](test_review.py) · [Related SAP access review](https://github.com/BartoszWadowski/sap-access-review)

## Reproduce the result

From the extracted repository, run with Python 3.10+ and the standard library. The first command regenerates `findings.csv`.

```sh
python review.py
python -m unittest -v
```

To test P02-10, change its received quantity from 80 to 90 in a copy and rerun the review. The invoice clears the quantity check. Restore the original input before running the baseline tests.

**Scope.** This is an offline demonstration. It cannot change SAP data or authorise payments. [Assumptions, control owners and evidence](controls.md).

Bartosz Wadowski
