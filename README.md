# TPU 2x2 — Systolic array πολλαπλασιασμού πινάκων (Tiny Tapeout)

![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg) ![](../../workflows/test/badge.svg)

Ψηφιακό chip για το [Tiny Tapeout](https://tinytapeout.com) που πολλαπλασιάζει δύο πίνακες 2x2 με **signed 3-bit** στοιχεία, χρησιμοποιώντας ένα **systolic array** από 4 processing elements (PE). Κάθε στοιχείο του αποτελέσματος είναι **signed 7-bit**.

- **Top module:** `tt_um_tpu_2x2`
- **Γλώσσα:** SystemVerilog
- **Μέγεθος:** 1x1 tile
- **Ρολόι:** 10 MHz
- **Διάρκεια ενός πολλαπλασιασμού:** 7 κύκλοι ρολογιού μετά το `start`

## Πώς δουλεύει (περίληψη)

`C = A × B`, όπου:

```
C00 = A00·B00 + A01·B10        C01 = A00·B01 + A01·B11
C10 = A10·B00 + A11·B10        C11 = A10·B01 + A11·B11
```

Κάθε PE συσσωρεύει τα γινόμενα για ένα στοιχείο του C (MAC: `acc += a·b`). Τα στοιχεία του A ρέουν οριζόντια και του B κάθετα, με καθυστέρηση ενός κύκλου ανά PE. Ένας μικρός controller (μετρητής 3 bit) δίνει τα δεδομένα στη σωστή, «λοξή», σειρά.

```
          b_col0        b_col1
             │             │
             ▼             ▼
a_row0 ──► PE00 ──a──► PE01
             │b           │b
             ▼            ▼
a_row1 ──► PE10 ──a──► PE11
```

Αναλυτική εξήγηση στο [`docs/design_notes.md`](docs/design_notes.md) και χρήση του chip στο [`docs/info.md`](docs/info.md).

## Δομή του repo

```
.
├── info.yaml              # Πληροφορίες project για το Tiny Tapeout (pinout, source files)
├── src/
│   ├── project.v         # tt_um_tpu_2x2 (top): pins, edge detect του start, επιλογή εξόδου
│   ├── controller.sv      # my_controller: μετρητής κύκλων και τροφοδοσία δεδομένων
│   ├── array.sv           # my_array: 4 PE σε πλέγμα 2x2
│   └── PE.sv              # my_pe: συσσωρευτής (MAC) και καταχωρητές pass-through
├── sim/
│   └── tb_tpu.sv          # Testbench SystemVerilog (Icarus Verilog → wave.vcd για Surfer)
├── test/                  # Tests του Tiny Tapeout (cocotb), τρέχουν αυτόματα στο GitHub Actions
│   ├── test.py
│   ├── tb.v
│   └── Makefile
├── docs/
│   ├── info.md            # Datasheet (πώς δουλεύει / πώς το δοκιμάζεις)
│   └── design_notes.md    # Αναλυτική τεκμηρίωση σχεδιασμού
└── reports/               # Logs προσομοίωσης, waveforms και reports physical design
```

## Pinout

| Pin          | Κατεύθυνση | Λειτουργία                                        |
|--------------|-----------|----------------------------------------------------|
| `ui[0]`      | in        | `start` (ανερχόμενη ακμή ξεκινά τον υπολογισμό)     |
| `ui[2:1]`    | in        | `read_sel`: 00=C00, 01=C01, 10=C10, 11=C11          |
| `uio[2:0]`   | in        | `a` (signed 3-bit)                                  |
| `uio[5:3]`   | in        | `b` (signed 3-bit)                                  |
| `uo[6:0]`    | out       | `c` (επιλεγμένο αποτέλεσμα, signed 7-bit)           |
| `uo[7]`      | out       | `done`                                              |

## Πρωτόκολλο χρήσης

Κύκλος 0 είναι εκείνος όπου το `start` είναι ψηλά.

| Κύκλος | `a` (uio[2:0]) | `b` (uio[5:3]) |
|--------|----------------|----------------|
| 0      | —              | — (`start`=1)  |
| 1      | αγνοείται      | αγνοείται      |
| 2      | A00            | B00            |
| 3      | A10            | B01            |
| 4      | A01            | B10            |
| 5      | A11            | B11            |
| 6      | αγνοείται      | αγνοείται      |
| 7      | `done` = 1 — διάβασε το αποτέλεσμα με `read_sel` |

**Παράδειγμα:** `A = [[1,2],[3,-1]]`, `B = [[2,0],[1,-2]]` δίνει `C = [[4,-4],[5,2]]`.

## Προσομοίωση (Icarus Verilog + Surfer)

Το testbench είναι το `sim/tb_tpu.sv`. Χρειάζεται μόνο ο [Icarus Verilog](https://steveicarus.github.io/iverilog/) (`iverilog`, `vvp`). Από τον φάκελο `sim/`:

```bash
iverilog -g2012 -s tb_tpu -o a.out tb_tpu.sv ../src/project.v ../src/PE.sv ../src/array.sv ../src/controller.sv
vvp a.out
```

Στο PowerShell των Windows, για να αποθηκευτεί και η έξοδος σε αρχείο: `vvp a.out | Tee-Object sim_log.txt`. Σε Linux: `vvp a.out | tee sim_log.txt`.

Το testbench τρέχει 30 πολλαπλασιασμούς και για καθένα διαβάζει και τα 4 αποτελέσματα μέσω `read_sel`, συγκρίνοντάς τα με τον σωστό υπολογισμό. Στο τέλος εμφανίζει `ΟΛΑ ΤΑ TESTS ΠΕΡΑΣΑΝ` ή τις αποτυχίες. Τα σενάρια είναι:

- το παράδειγμα του datasheet,
- πολλαπλασιασμός με μοναδιαίο και μηδενικό πίνακα,
- ακραίες τιμές (όλα −4 δίνει 32, το μέγιστο μέγεθος που χωράει σε 7 bit),
- start που μένει ψηλά για πολλούς κύκλους,
- 20 τυχαίοι πολλαπλασιασμοί συνεχόμενα χωρίς reset.

### Waveforms

Το testbench γράφει το αρχείο `wave.vcd` στον φάκελο `sim/`. Άνοιξέ το με το [Surfer](https://surfer-project.org/): **File → Open file…** και διάλεξε το `wave.vcd`. Στη λίστα Scopes επέλεξε το module (π.χ. `tb_tpu`, `dut`, `ctrl`, `arr`) και από τη λίστα Variables πρόσθεσε τα σήματα που θες (`clk`, `rst_n`, `ui_in`, `uio_in`, `uo_out`, `cnt`, `acc00`…`acc11`).

### Tests του Tiny Tapeout (cocotb)

Ο φάκελος `test/` περιέχει τα tests του template (cocotb) και τρέχουν αυτόματα στο GitHub Actions σε κάθε push. Δεν χρειάζεται να τα τρέξεις τοπικά.

## Reports

Τα logs προσομοίωσης, οι κυματομορφές και τα reports του physical design αποθηκεύονται στον φάκελο [`reports/`](reports/). Τα στοιχεία του physical design προέρχονται από το GDS workflow του GitHub Actions (LibreLane 3.0.14, PDK sky130A, ρολόι 100 ns = 10 MHz). Αναλυτικά στο [`reports/physical_design/summary.md`](reports/physical_design/summary.md).

| Στοιχείο | Τιμή |
|----------|------|
| Tests (RTL, `sim/tb_tpu.sv`) | 30/30 PASS |
| Tests (gate-level, cocotb) | 6/6 PASS, 0 αποτυχίες |
| Precheck του Tiny Tapeout | 17/17 ✅ (Magic DRC, KLayout FEOL/BEOL, pin/boundary/power/layer checks κ.ά.) |
| Μέγεθος | 1x1 tile, die 161 × 111.52 µm (17 955 µm²) |
| Area standard cells | 6 071 µm² (773 cells, χωρίς filler), utilization 36.8% |
| Area μετά τη σύνθεση | 4 991 µm² (479 cells), εκ των οποίων 20% sequential |
| Power (nominal, 1.8 V, 25 °C) | 160.9 µW συνολικά: 94.8 µW internal, 66.1 µW switching, 17.7 nW leakage |
| STA setup | Κανένα violation σε κανένα από τα 9 corners· χειρότερο slack +56.04 ns (ss, 100 °C, 1.60 V) |
| STA hold | Κανένα violation σε κανένα από τα 9 corners· χειρότερο slack +0.117 ns (ff, −40 °C, 1.95 V) |
| LVS | 0 σφάλματα (όλοι οι μετρητές device/net/pin = 0) |
| DRC | Magic DRC = 0, routing DRC = 0, antenna violations = 0 |
| Max slew | 32 παραβιάσεις μόνο στο πιο αργό corner (ss, 100 °C, 1.60 V)· 0 στα typical και fast corners |

## Γνωστοί περιορισμοί

- Δεν υπάρχει synchronizer στα `a`, `b`, `start`, `read_sel`· διαβάζονται απευθείας από τα pins.
- Τα `a`/`b` πρέπει να δίνονται στους σωστούς κύκλους (2–5 μετά το start).
- Δεν υπάρχει bias (`C = A·B + bias`).
- Το αποτέλεσμα είναι έγκυρο μόνο όταν `done = 1`.

## Συγγραφείς

- _ΟΝΟΜΑ ΕΠΩΝΥΜΟ_ — _ΤΜΗΜΑ / ΜΑΘΗΜΑ / ΙΔΡΥΜΑ_

## Άδεια χρήσης

Apache-2.0 (όπως το template του Tiny Tapeout).