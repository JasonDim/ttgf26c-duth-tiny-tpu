# Verification: duth_tiny_tpu

- upstream commit: `d0df6b5c490bbe7539d623fd354c617ba50a3095`
- migration commit: `48a59183435133844970ba19d6e8daa9c5e6f2c0` (branch ttgf26c-migration)
- flow: LibreLane 3.0.14, PDK gf180mcuD 54435919abffb937387ec956209f9cf5fd2dfbee (harden/GL), precheck PDK e8daeda7, tt-support-tools 53ac72e
- RTL changes vs upstream: none (byte-identical)

| Step | Result |
|---|---|
| Harden (synth→PnR→signoff, GDS/LEF) | PASS |
| RTL cocotb | PASS — RESULT: PASS  testcases=6 failures=0  (/foss/designs/DUTh_TT |
| Gate-level cocotb (GF180 cells) | PASS — RESULT: PASS  testcases=6 failures=0  (/foss/designs/DUTh_TT |
| Official precheck | PASS — PRECHECK exit=0 testcases=13 failures=0  (/foss/designs/DUTh_TTGF26c_students/builds/duth_tiny_tpu/final/precheck/precheck/reports/results.md) |
| Docs check | PASS |

## Physical / timing

| Metric | Value |
|---|---|
| stdcell_count (excl. fill/tap/endcap via synth) | 961 |
| synth_cell_count | 961 |
| stdcell_area_um2 | 16086.4 |
| die_bbox | 0.0 0.0 346.64 160.72 |
| utilization_stdcell | 0.309551 |
| setup_ws_worst_ns | 43.358693862542616 |
| setup_tns_worst_ns | 0 |
| hold_ws_worst_ns | 0.5259165474194586 |
| hold_tns_worst_ns | 0 |
| setup_vio_count | 0 |
| hold_vio_count | 0 |
| setup_r2r_ws_worst_ns | inf |
| max_slew_vio | 124 |
| max_cap_vio | 1 |
| max_fanout_vio | 0 |
| route_drc_errors | 0 |
| route_wirelength_um | 16726 |
| magic_drc_errors | 0 |
| klayout_drc_errors | n/a |
| lvs_errors | 0 |
| lvs_unmatched | 0 |
| antenna_violating_nets | 0 |
| antenna_violating_pins | 0 |
| illegal_overlaps | 0 |
| xor_diff | n/a |
| lint_errors | 0 |
| lint_warnings | 9 |
| inferred_latches | 0 |
| power_total_W | 0.0009095195564441383 |
| setup_ws[max_ff_n40C_3v60] | 55.03582101383571 |
| hold_ws[max_ff_n40C_3v60] | 0.5407042744364813 |
| setup_ws[max_ss_125C_3v00] | 43.358693862542616 |
| hold_ws[max_ss_125C_3v00] | 2.5390592569343697 |
| setup_ws[max_tt_025C_3v30] | 51.53872141605842 |
| hold_ws[max_tt_025C_3v30] | 1.1416380386399811 |
| setup_ws[min_ff_n40C_3v60] | 55.227646241634055 |
| hold_ws[min_ff_n40C_3v60] | 0.5259165474194586 |
| setup_ws[min_ss_125C_3v00] | 43.97976152186712 |
| hold_ws[min_ss_125C_3v00] | 2.496410704371026 |
| setup_ws[min_tt_025C_3v30] | 51.864178419950534 |
| hold_ws[min_tt_025C_3v30] | 1.1189089971255215 |
| setup_ws[nom_ff_n40C_3v60] | 55.139744997307155 |
| hold_ws[nom_ff_n40C_3v60] | 0.5352313188595034 |
| setup_ws[nom_ss_125C_3v00] | 43.69130958469997 |
| hold_ws[nom_ss_125C_3v00] | 2.521812163803642 |
| setup_ws[nom_tt_025C_3v30] | 51.715525769997974 |
| hold_ws[nom_tt_025C_3v30] | 1.132646786198462 |

Artifacts: `/foss/designs/DUTh_TTGF26c_students/builds/duth_tiny_tpu/final/harden/tt_submission/`
    bb0b690836f76b5f671404398546497a4004092dfa17955881f9c5636700cf7a  tt_um_tpu_2x2.gds
    c4c3ec9b9362cc6f8d18d9b8d49b67a5ed6b02abefdd8e836575661d19bba90d  tt_um_tpu_2x2.lef
    114b5e8c75e17a8fd6275a79a580851128991e38afe77c665be8595646a4aa71  tt_um_tpu_2x2.v

## Timing classification

| Item | Result |
|---|---|
| Official TT flow acceptance (setup gate = TT corners, hold = all) | PASS |
| Typical-corner (TT) setup closure @ 10.000 MHz | PASS (WNS +51.54 ns) |
| All-corner setup closure (TT/SS/FF x nom/min/max) | PASS (worst +43.36 ns) |
| All-corner hold closure | PASS (worst +0.53 ns) |
| Estimated max frequency at TT / at all corners (from WNS) | 20.6 MHz / 17.7 MHz |
| Electrical DRV warnings (max slew / cap / fanout) | 124 / 1 / 0 |

| Corner | Setup WS (ns) | Hold WS (ns) |
|---|---|---|
| max_ff_n40C_3v60 | +55.04 | +0.54 |
| max_ss_125C_3v00 | +43.36 | +2.54 |
| max_tt_025C_3v30 | +51.54 | +1.14 |
| min_ff_n40C_3v60 | +55.23 | +0.53 |
| min_ss_125C_3v00 | +43.98 | +2.50 |
| min_tt_025C_3v30 | +51.86 | +1.12 |
| nom_ff_n40C_3v60 | +55.14 | +0.54 |
| nom_ss_125C_3v00 | +43.69 | +2.52 |
| nom_tt_025C_3v30 | +51.72 | +1.13 |

## Notes
- The student cocotb suite (6 tests: example, reset state, identity/zero, signed extremes incl. negative operands, back-to-back, start held high) covers PE arithmetic, signed MAC, the 2x2 matmul, scheduling, start/done, result selection and reset. No supplemental tests were needed.
- 9 pre-existing Verilator lint warnings: 8 × PINCONNECTEMPTY (intentionally unconnected edge-PE outputs, array.sv), 1 × SYNCASYNCNET (rst_n, project.v:36). RTL unchanged.
