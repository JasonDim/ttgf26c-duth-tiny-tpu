# Verification summary: Tiny TPU — 2x2 systolic matrix multiplier (`tt_um_tpu_2x2`)

GF180MCU (`gf180mcuD`, `gf180mcu_fd_sc_mcu7t5v0`), Tiny Tapeout TTGF26c, 1x1 tile, **10 MHz**.
Local sign-off (DUTh-FET Lab, 2026-12-07): **GO**. Verified design commit: `48a59183435133844970ba19d6e8daa9c5e6f2c0`
(this publication commit adds documentation only).

| Check | Result |
|---|---|
| RTL vs original student RTL | byte-identical (no functional modification) |
| Synthesis / place & route (LibreLane 3.0.14, as used by `tt-gds-action@ttgf26c`) | PASS: 519 logic cells, 31 % utilisation |
| Setup timing, all 9 corners (TT/SS/FF × nom/min/max RC) | worst +43.36 ns (reg→reg +55.48 ns, in→reg +53.42 ns, reg→out +64.46 ns, in→out +43.36 ns) |
| Hold timing, all corners | worst +0.53 ns |
| DRC / LVS / antenna | clean (route DRC 0, Magic DRC 0, LVS 0, antenna 0) |
| Official Tiny Tapeout precheck (local) | 13/13 PASS (incl. GF180 KLayout DRC) |
| RTL simulation (student cocotb tests) | PASS |
| Gate-level simulation (GF180 cells) | PASS |
| Formal equivalence RTL ↔ final netlist (Yosys) | proven 71/71 |
| Datasheet | [datasheet.pdf](datasheet.pdf) |

Files: `STA_AUDIT.md` (path groups per corner, DRV, clock skew), `IO_REQUIREMENTS.md` (external setup/hold per pin),
`precheck_results.md`, `*_results.xml` (cocotb), `supplemental_tests/` (focused sign-off tests, where used),
`VERIFY_local.md` (local run record; paths refer to the verification workstation).

Official GitHub Actions results for the published commit are shown in the repository's **Actions** tab.
