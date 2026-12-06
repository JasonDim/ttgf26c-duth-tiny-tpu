# TPU 2x2 — Systolic array matrix multiplier (Tiny Tapeout)

![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg) ![](../../workflows/test/badge.svg)

> ## Original student project: GF180MCU adaptation
> This project was originally designed and developed by **Giorgos Vasileiadis** as part of the Integrated Circuit Design
> course at Democritus University of Thrace, Greece.
>
> The original design and intellectual contributions belong to the credited student authors.
>
> This repository contains the GF180MCU / TTGF26c adaptation, physical implementation and verification of their
> original design, coordinated by Iason Dimopoulos at the DUTh-FET Lab.
>
> The original student RTL has been preserved without functional modifications.
>
> **Original repository: [georgevassil/duth_tiny_tpu](https://github.com/georgevassil/duth_tiny_tpu)** (the students' original academic work). This repository is a
> maintained GF180 adaptation, not a replacement for it. See [AUTHORS.md](AUTHORS.md) for full attribution.
>
> GF180 operating frequency: **10 MHz** (1x1 tile) · Verification summary: [verification/](verification/README.md)


A digital chip for [Tiny Tapeout](https://tinytapeout.com) that multiplies two 2x2 matrices with **signed 3-bit** elements, using a **systolic array** of 4 processing elements (PEs). Each element of the result is a **signed 7-bit** value.

- **Top module:** `tt_um_tpu_2x2`
- **Language:** SystemVerilog
- **Size:** 1x1 tile
- **Clock:** 10 MHz
- **Duration of one multiplication:** 7 clock cycles after `start`

## How it works (summary)

`C = A × B`, where:

```
C00 = A00·B00 + A01·B10        C01 = A00·B01 + A01·B11
C10 = A10·B00 + A11·B10        C11 = A10·B01 + A11·B11
```

Each PE accumulates the products for one element of C (MAC: `acc += a·b`). The elements of A flow horizontally and the elements of B flow vertically, with a one-cycle delay per PE. A small controller (a 3-bit counter) feeds the data in the correct, "skewed" order.

```
          b_col0        b_col1
             │             │
             ▼             ▼
a_row0 ──► PE00 ──a──► PE01
             │b           │b
             ▼            ▼
a_row1 ──► PE10 ──a──► PE11
```

A detailed explanation is in [`docs/design_notes.md`](docs/design_notes.md), and how to use the chip is in [`docs/info.md`](docs/info.md).

## Repository structure

```
.
├── info.yaml              # Tiny Tapeout project information (pinout, source files)
├── src/
│   ├── project.v          # tt_um_tpu_2x2 (top): pins, start edge detect, output selection
│   ├── controller.sv      # my_controller: cycle counter and data feeding
│   ├── array.sv           # my_array: 4 PEs in a 2x2 grid
│   └── PE.sv              # my_pe: accumulator (MAC) and pass-through registers
├── sim/
│   └── tb_tpu.sv          # SystemVerilog testbench (Icarus Verilog → wave.vcd for Surfer)
├── test/                  # Tiny Tapeout tests (cocotb), run automatically on GitHub Actions
│   ├── test.py
│   ├── tb.v
│   └── Makefile
├── docs/
│   ├── info.md            # Datasheet (how it works / how to test it)
│   └── design_notes.md    # Detailed design documentation
└── reports/               # Simulation logs, waveforms and physical design reports
```

## Pinout

| Pin          | Direction | Function                                            |
|--------------|-----------|------------------------------------------------------|
| `ui[0]`      | in        | `start` (a rising edge starts the computation)       |
| `ui[2:1]`    | in        | `read_sel`: 00=C00, 01=C01, 10=C10, 11=C11           |
| `uio[2:0]`   | in        | `a` (signed 3-bit)                                   |
| `uio[5:3]`   | in        | `b` (signed 3-bit)                                   |
| `uo[6:0]`    | out       | `c` (selected result, signed 7-bit)                  |
| `uo[7]`      | out       | `done`                                               |

## Usage protocol

Cycle 0 is the cycle in which `start` is high.

| Cycle | `a` (uio[2:0]) | `b` (uio[5:3]) |
|-------|----------------|----------------|
| 0     | —              | — (`start`=1)  |
| 1     | ignored        | ignored        |
| 2     | A00            | B00            |
| 3     | A10            | B01            |
| 4     | A01            | B10            |
| 5     | A11            | B11            |
| 6     | ignored        | ignored        |
| 7     | `done` = 1 — read the result with `read_sel` |

**Example:** `A = [[1,2],[3,-1]]`, `B = [[2,0],[1,-2]]` gives `C = [[4,-4],[5,2]]`.

## Simulation (Icarus Verilog + Surfer)

The testbench is `sim/tb_tpu.sv`. It only needs [Icarus Verilog](https://steveicarus.github.io/iverilog/) (`iverilog`, `vvp`). From the `sim/` folder:

```bash
iverilog -g2012 -s tb_tpu -o a.out tb_tpu.sv ../src/project.v ../src/PE.sv ../src/array.sv ../src/controller.sv
vvp a.out
```

In Windows PowerShell, to also save the output to a file: `vvp a.out | Tee-Object sim_log.txt`. On Linux: `vvp a.out | tee sim_log.txt`.

The testbench runs 30 multiplications and, for each one, reads all 4 results through `read_sel` and compares them with the correct value. At the end it prints either that all tests passed or the failures. The scenarios are:

- the datasheet example,
- multiplication by the identity and zero matrices,
- extreme values (all −4 gives 32, the largest magnitude that fits in 7 bits),
- `start` held high for many cycles,
- 20 random multiplications in a row without reset.

### Waveforms

The testbench writes the file `wave.vcd` in the `sim/` folder. Open it with [Surfer](https://surfer-project.org/): **File → Open file…** and choose `wave.vcd`. In the Scopes list select the module (e.g. `tb_tpu`, `dut`, `ctrl`, `arr`) and from the Variables list add the signals you want (`clk`, `rst_n`, `ui_in`, `uio_in`, `uo_out`, `cnt`, `acc00`…`acc11`).

### Tiny Tapeout tests (cocotb)

The `test/` folder contains the template's cocotb tests, which run automatically on GitHub Actions on every push. You do not need to run them locally.

## Reports

Simulation logs, waveforms and physical design reports are stored in the [`reports/`](reports/) folder. The physical design figures come from the GDS workflow on GitHub Actions (LibreLane 3.0.14, sky130A PDK, 100 ns clock period = 10 MHz). Details are in [`reports/physical_design/summary.md`](reports/physical_design/summary.md).

| Item | Value |
|------|-------|
| Tests (RTL, `sim/tb_tpu.sv`) | 30/30 PASS |
| Tests (gate-level, cocotb) | 6/6 PASS, 0 failures |
| Tiny Tapeout precheck | 17/17 ✅ (Magic DRC, KLayout FEOL/BEOL, pin/boundary/power/layer checks, etc.) |
| Size | 1x1 tile, die 161 × 111.52 µm (17,955 µm²) |
| Standard-cell area | 6,071 µm² (773 cells, excluding filler), utilization 36.8% |
| Area after synthesis | 4,991 µm² (479 cells), of which 20% sequential |
| Power (nominal, 1.8 V, 25 °C) | 160.9 µW total: 94.8 µW internal, 66.1 µW switching, 17.7 nW leakage |
| STA setup | No violations in any of the 9 corners; worst slack +56.04 ns (ss, 100 °C, 1.60 V) |
| STA hold | No violations in any of the 9 corners; worst slack +0.117 ns (ff, −40 °C, 1.95 V) |
| LVS | 0 errors (all device/net/pin counters = 0) |
| DRC | Magic DRC = 0, routing DRC = 0, antenna violations = 0 |
| Max slew | 32 violations in the slowest corner only (ss, 100 °C, 1.60 V); 0 in the typical and fast corners |

## Known limitations

- There is no synchronizer on `a`, `b`, `start` and `read_sel`; they are read directly from the pins.
- `a`/`b` must be provided in the correct cycles (2–5 after start).
- There is no bias (`C = A·B + bias`).
- The result is only valid when `done = 1`.

## Authors

- Giorgos Vasileiadis — Department of Electrical and Computer Engineering, Democritus University of Thrace (DUTH)

## License

Apache-2.0 (same as the Tiny Tapeout template).