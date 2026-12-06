# DATA_daduskursusfdsl – Analiza Prezensa Klase Python & Cyber Security (FDSL)

Projetu ida-ne'e analiza **prezensa (prezensa / la prezensa)** partisipante kursu Open Source FDSL
husi file Excel lista atendénsia, no kria relatóriu, grafiku no dashboard iha lian Tetun.

## Estrutura folder

```
DATA_daduskursusfdsl/
├── dataset/                  # PASU 0 – tau file Excel (.xlsx) iha ne'e
├── modules/
│   ├── __init__.py
│   ├── config.py             # konfigurasaun (sheet, kódigu 5/0, limite kategoria)
│   ├── loader.py             # PASU 1 – lee no moos dadus Excel
│   ├── analiza.py            # PASU 2 – kalkula prezensa, la prezensa, % prezensa, kategoria
│   ├── grafiku.py            # PASU 3 – kria grafiku PNG (matplotlib)
│   └── relatoriu.py          # PASU 4 – kria relatóriu HTML no Excel
├── output/                   # rezultadu (kria automatiku)
│   ├── grafiku/*.png
│   ├── relatoriu.html
│   └── rezultadu_analiza.xlsx
├── venv/                     # ambiente virtual Python
├── main.py                   # halo analiza kompletu husi terminal
├── dashboard.py              # dashboard interativu (Streamlit)
├── requirements.txt          # biblioteka ne'ebé presiza
└── README.md
```

## Fluxu dadus

```
dataset/*.xlsx → loader.py → analiza.py → grafiku.py → relatoriu.py → output/
                                 └──────────→ dashboard.py (browser)
```

## Kódigu iha lista atendénsia

| Valor | Signifika |
|-------|-----------|
| 5     | Prezensa |
| 0     | La prezensa |
| mamuk | La iha rejistu (la konta hanesan prezensa) |

**% prezensa** = sorumutu prezensa ÷ total sorumutu ne'ebé la'o × 100

| Kategoria | Limite |
|-----------|--------|
| Di'ak     | ≥ 75% |
| Natoon    | 50 – 74% |
| Ki'ik     | < 50% |

## Instalasaun (dala ida de'it)

```bash
cd /opt/lampp/htdocs/DATA_daduskursusfdsl
python3 -m venv venv          # se venv seidauk iha
source venv/bin/activate
pip install -r requirements.txt
```

## Oinsá uza

```bash
source venv/bin/activate

# 1) Relatóriu HTML + Excel + grafiku
python main.py
#    loke: http://localhost/DATA_daduskursusfdsl/output/relatoriu.html

# 2) Dashboard interativu
streamlit run dashboard.py
#    loke: http://localhost:8501
```

## Fokus programa

Analiza konta de'it partisipante programa **Python** no **Cyber Security**.
Partisipante seluk (Pakote, Zentyal & Proxmox, programa mamuk) hasai hotu husi analiza. Atu muda, edita `PROGRAMA_FOKUS` iha `modules/config.py`:

```python
PROGRAMA_FOKUS = ["Python", "Cyber Security"]
```

## Analiza ne'ebé halo

- % prezensa kada partisipante no kada sorumutu (S1–S9)
- % prezensa "rejistu de'it" = prezensa ÷ (prezensa + la prezensa), la konta sorumutu mamuk
- Prezensa tuir programa no grafiku Python vs Cyber Security kada sorumutu
- Lista partisipante ne'ebé presiza akompañamentu (Ki'ik ka la prezensa sorumutu rua ikus)

## Aumenta klase foun

Loke `modules/config.py` no aumenta naran sheet iha `SHEETS_ATENDENSIA`:

```python
SHEETS_ATENDENSIA = {
    "Atendance List Python and Cyber": "Python & Cyber Security",
    # "NARAN SHEET FOUN": "Naran Klase Foun",   <- hasai '#' atu aumenta klase
}
```

Sheet foun tenke iha koluna **Naran** no linha ho númeru sorumutu **1, 2, 3, ...**
