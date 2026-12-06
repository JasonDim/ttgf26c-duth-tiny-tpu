# Authors and attribution

## Original student designers and authors
**Tiny TPU — 2x2 systolic matrix multiplier** (`tt_um_tpu_2x2`) was originally designed and developed by students of the
Integrated Circuit Design course at the Democritus University of Thrace (DUTh), Greece:

- Giorgos Vasileiadis

Source of the names: README "Authors" section: "Giorgos Vasileiadis — Department of Electrical and Computer Engineering, Democritus University of Thrace (DUTH)"; info.yaml: "Duth Team".

GitHub accounts of the original authors (taken from the original repository and its commit history):
- [@georgevassil](https://github.com/georgevassil): repository owner and author of all original commits

## Original repository
- Original repository: **[georgevassil/duth_tiny_tpu](https://github.com/georgevassil/duth_tiny_tpu)** (owner: [@georgevassil](https://github.com/georgevassil))
- Original commit that this adaptation is based on: `d0df6b5c490bbe7539d623fd354c617ba50a3095`
- Original contribution: 2x2 systolic-array matrix multiplier for signed 3-bit operands (processing elements, array, controller), cocotb tests and design documentation.

The original design, RTL, testbenches, documentation and all intellectual contributions belong to the credited student
authors. The complete original Git history, with the students' genuine commit authorship, is preserved in this repository.
The original repository was created from the Tiny Tapeout template; template commits by its authors (Tiny Tapeout)
are part of the preserved history where present.

## GF180MCU / TTGF26c adaptation
- GF180MCU (`gf180mcuD`) technology migration for the Tiny Tapeout TTGF26c shuttle, physical implementation (LibreLane),
  timing closure and verification: **Iason Dimopoulos**, DUTh-FET Lab, Democritus University of Thrace (DUTh).
- The student RTL was preserved without functional modifications (byte-identical to the original commit).
- Final operating frequency: **10 MHz**; one 1x1 GF180 tile. Local sign-off status: **GO**.

## Institutional context
DUTh-FET Lab, Democritus University of Thrace (DUTh), Greece: Integrated Circuit Design course,
IEEE-sponsored open-silicon educational fabrication programme (Tiny Tapeout TTGF26c).

## Licence and modifications
The original project is licensed under the Apache License 2.0 (see `LICENSE`, unchanged). All original copyright and
licence notices are preserved. In accordance with Apache-2.0 section 4(b), the following files were modified (or added)
by Iason Dimopoulos for the GF180MCU/TTGF26c adaptation (commit `48a5918`; see the Git history for details):

- `.devcontainer/Dockerfile`
- `.github/workflows/docs.yaml`
- `.github/workflows/fpga.yaml`
- `.github/workflows/gds.yaml`
- `info.yaml`
- `test/Makefile`
- `AUTHORS.md`, the attribution section of `README.md`, `verification/` (publication documentation)
