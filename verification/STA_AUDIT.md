# All-corner STA audit: tt_um_tpu_2x2

Netlist `/foss/designs/DUTh_TTGF26c_students/builds/duth_tiny_tpu/final/harden/runs/wokwi/final/nl/tt_um_tpu_2x2.nl.v`, SDC `/foss/designs/DUTh_TTGF26c_students/builds/duth_tiny_tpu/final/harden/runs/wokwi/final/sdc/tt_um_tpu_2x2.sdc` (LibreLane/TT generic constraints), propagated clocks, SPEF per RC corner.

Setup (max) worst slack ns [violating endpoints / endpoints] per path group:

| Corner | reg→reg | in→reg | reg→out | in→out | Hold worst | Hold TNS | DRV slew/cap/fanout | Unconstr. | Clk insertion min/max, skew |
|---|---|---|---|---|---|---|---|---|---|
| nom_tt_025C_3v30 | +78.17 [0/45] | +67.10 [0/46] | +72.20 [0/8] | +51.72 [0/7] | +1.13 | +0.00 | 0/1/0 | 0 | 0.95/1.06, 0.11 |
| min_tt_025C_3v30 | +78.41 [0/45] | +67.29 [0/46] | +72.32 [0/8] | +51.86 [0/7] | +1.12 | +0.00 | 0/1/0 | 0 | 0.94/1.05, 0.11 |
| max_tt_025C_3v30 | +77.88 [0/45] | +66.87 [0/46] | +72.05 [0/8] | +51.54 [0/7] | +1.14 | +0.00 | 0/1/0 | 0 | 0.96/1.07, 0.11 |
| nom_ss_125C_3v00 | +56.04 [0/45] | +53.88 [0/46] | +64.75 [0/8] | +43.69 [0/7] | +2.52 | +0.00 | 124/1/0 | 0 | 1.82/2.04, 0.22 |
| min_ss_125C_3v00 | +56.49 [0/45] | +54.25 [0/46] | +64.99 [0/8] | +43.98 [0/7] | +2.50 | +0.00 | 109/1/0 | 0 | 1.80/2.02, 0.21 |
| max_ss_125C_3v00 | +55.48 [0/45] | +53.42 [0/46] | +64.46 [0/8] | +43.36 [0/7] | +2.54 | +0.00 | 124/1/0 | 0 | 1.84/2.06, 0.22 |
| nom_ff_n40C_3v60 | +87.52 [0/45] | +72.68 [0/46] | +75.37 [0/8] | +55.14 [0/7] | +0.54 | +0.00 | 0/1/0 | 0 | 0.57/0.64, 0.07 |
| min_ff_n40C_3v60 | +87.66 [0/45] | +72.79 [0/46] | +75.44 [0/8] | +55.23 [0/7] | +0.53 | +0.00 | 0/1/0 | 0 | 0.56/0.63, 0.07 |
| max_ff_n40C_3v60 | +87.35 [0/45] | +72.55 [0/46] | +75.28 [0/8] | +55.04 [0/7] | +0.54 | +0.00 | 0/1/0 | 0 | 0.58/0.65, 0.07 |

Setup TNS (ns) per group, worst corner:

- reg2reg: +0.000
- in2reg: +0.000
- reg2out: +0.000
- in2out: +0.000

Critical paths (setup) at the worst corner per group:

- reg2reg: +55.479 ns @ max_ss_125C_3v00: `_881_` → `_869_`
- in2reg: +53.422 ns @ max_ss_125C_3v00: `uio_in[1]` → `_869_`
- reg2out: +64.462 ns @ max_ss_125C_3v00: `_881_` → `uo_out[7]`
- in2out: +43.359 ns @ max_ss_125C_3v00: `ui_in[2]` → `uo_out[2]`
