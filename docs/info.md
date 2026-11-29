<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

This project is a tiny TPU: a 2x2 **systolic array** that multiplies two 2x2 matrices of signed 3-bit integers (range -4 to 3) and produces a 2x2 result matrix `C = A x B`, with each element stored as a signed 7-bit value.

The design is made of three blocks:

- **Processing element (PE)**: each PE holds a 7-bit signed accumulator. When both of its inputs (`a` and `b`) are valid, it computes `acc = acc + a * b`, and passes `a` to its right neighbour and `b` to its lower neighbour on the next clock edge. A `clear` signal resets the accumulator and the data being passed along.
- **Array**: four PEs connected in a 2x2 grid. `A` values enter from the left (row 0 and row 1) and flow to the right. `B` values enter from the top (column 0 and column 1) and flow downwards. PE(i,j) accumulates the result element `C[i][j]`.
- **Controller**: a small state machine (a 3-bit cycle counter) that, after a `start` pulse, clears the accumulators and then feeds the values that are present on the `a` and `b` input pins into the array, one pair per clock cycle, in the skewed order a systolic array needs. When everything has been computed it raises `done`.

The values are fed in this order, so that the right operands meet in the right PE:

| Cycle after start | Meaning                    | `a` pins | `b` pins |
|-------------------|----------------------------|----------|----------|
| 0                 | `start` is high            | -        | -        |
| 1                 | accumulators are cleared   | ignored  | ignored  |
| 2                 | feeds PE(0,0)              | A00      | B00      |
| 3                 | feeds PE(1,0) and PE(0,1)  | A10      | B01      |
| 4                 | feeds PE(0,0) and PE(1,1)  | A01      | B10      |
| 5                 | feeds PE(1,0) and PE(0,1)  | A11      | B11      |
| 6                 | PE(1,1) finishes           | ignored  | ignored  |
| 7                 | `done` = 1, results ready  | ignored  | ignored  |

After the last step the four results are:

- C00 = A00*B00 + A01*B10
- C01 = A00*B01 + A01*B11
- C10 = A10*B00 + A11*B10
- C11 = A10*B01 + A11*B11

Only one result is visible on the output pins at a time. `read_sel` chooses which one: `00` = C00, `01` = C01, `10` = C10, `11` = C11.

The `start` input is edge-detected (only a rising edge starts a computation), so holding it high does not restart the computation over and over. The results stay available, with `done` high, until the next `start`.

### Pinout

| Pin          | Direction | Function                                      |
|--------------|-----------|-----------------------------------------------|
| `ui[0]`      | in        | `start`                                       |
| `ui[2:1]`    | in        | `read_sel` (which result element to output)   |
| `uio[2:0]`   | in        | `a` (signed 3-bit, two's complement)          |
| `uio[5:3]`   | in        | `b` (signed 3-bit, two's complement)          |
| `uo[6:0]`    | out       | `c` (selected result, signed 7-bit)           |
| `uo[7]`      | out       | `done`                                        |

All `uio` pins are used as inputs. Unused pins are ignored.

## How to test

1. Apply the clock (the design is intended for 10 MHz) and hold `rst_n` low for a few clock cycles, then release it.
2. Set `start` = 1 for (at least) one clock cycle, then set it back to 0. This is cycle 0.
3. In each of the following clock cycles, put the values on the `a` pins (`uio[2:0]`) and `b` pins (`uio[5:3]`) and keep them stable for the whole clock cycle:
   - cycle 1: nothing (accumulators are being cleared)
   - cycle 2: `a` = A00, `b` = B00
   - cycle 3: `a` = A10, `b` = B01
   - cycle 4: `a` = A01, `b` = B10
   - cycle 5: `a` = A11, `b` = B11
4. Wait until `done` (`uo[7]`) goes high (cycle 7).
5. Set `read_sel` (`ui[2:1]`) to 0, 1, 2 and 3 and read `c` (`uo[6:0]`) each time, interpreting it as a signed 7-bit two's complement number.

### Example

```
A = | 1  2 |      B = | 2  0 |      C = A x B = | 4  -4 |
    | 3 -1 |          | 1 -2 |                  | 5   2 |
```

| Cycle | `a` (uio[2:0]) | `b` (uio[5:3]) |
|-------|----------------|----------------|
| 2     | `001` (A00 = 1)  | `010` (B00 = 2)  |
| 3     | `011` (A10 = 3)  | `000` (B01 = 0)  |
| 4     | `010` (A01 = 2)  | `001` (B10 = 1)  |
| 5     | `111` (A11 = -1) | `110` (B11 = -2) |

Expected output on `uo[6:0]` once `done` = 1:

| `read_sel` | Element | `uo[6:0]`   | Value |
|------------|---------|-------------|-------|
| `00`       | C00     | `0000100`   | 4     |
| `01`       | C01     | `1111100`   | -4    |
| `10`       | C10     | `0000101`   | 5     |
| `11`       | C11     | `0000010`   | 2     |

Note that the largest possible magnitude is 32 (for example all inputs equal to -4), which still fits in the 7-bit signed result.

## External hardware

No external hardware is required. To test the chip, the inputs (`start`, `read_sel`, `a`, `b`) can be driven by the microcontroller on the Tiny Tapeout demo board (or by switches), and the outputs (`c`, `done`) can be read back by the microcontroller or shown on LEDs.
