# External I/O timing requirements: tt_um_tpu_2x2 (clock period 100 ns)

Setup req = how long before the capturing rising clk edge (at the tile pin) the input must be stable; hold req = how long after (negative = may change before the edge). Values are worst over 9 corners; also shown for TT.

| Input | Setup req worst (ns) [corner] | Setup req TT (ns) | Hold req worst (ns) | Setup endpoint |
|---|---|---|---|---|
| ena | unconnected / no register path | | | |
| rst_n | 2.11 [max_ss_125C_3v00] | 1.19 | 0.17 | _882_/RN |
| ui_in[0] | 6.42 [max_ss_125C_3v00] | 3.23 | 0.13 | _882_/D |
| ui_in[1] | 29.13 [max_ss_125C_3v00] | 24.81 | -20.96 | uo_out[6] |
| ui_in[2] | 36.64 [max_ss_125C_3v00] | 28.46 | -21.45 | uo_out[2] |
| ui_in[3] | unconnected / no register path | | | |
| ui_in[4] | unconnected / no register path | | | |
| ui_in[5] | unconnected / no register path | | | |
| ui_in[6] | unconnected / no register path | | | |
| ui_in[7] | unconnected / no register path | | | |
| uio_in[0] | 21.73 [max_ss_125C_3v00] | 10.80 | 0.26 | _869_/D |
| uio_in[1] | 26.58 [max_ss_125C_3v00] | 13.13 | -0.50 | _869_/D |
| uio_in[2] | 25.57 [max_ss_125C_3v00] | 12.62 | -0.60 | _869_/D |
| uio_in[3] | 21.64 [max_ss_125C_3v00] | 10.65 | 0.23 | _858_/D |
| uio_in[4] | 25.16 [max_ss_125C_3v00] | 12.35 | -0.64 | _844_/D |
| uio_in[5] | 22.84 [max_ss_125C_3v00] | 11.24 | -0.43 | _858_/D |
| uio_in[6] | unconnected / no register path | | | |
| uio_in[7] | unconnected / no register path | | | |

| Output | clk→out max (ns, worst corner) | clk→out min (ns, best corner) |
|---|---|---|
| uio_oe[0] | comb./none |  |
| uio_oe[1] | comb./none |  |
| uio_oe[2] | comb./none |  |
| uio_oe[3] | comb./none |  |
| uio_oe[4] | comb./none |  |
| uio_oe[5] | comb./none |  |
| uio_oe[6] | comb./none |  |
| uio_oe[7] | comb./none |  |
| uio_out[0] | comb./none |  |
| uio_out[1] | comb./none |  |
| uio_out[2] | comb./none |  |
| uio_out[3] | comb./none |  |
| uio_out[4] | comb./none |  |
| uio_out[5] | comb./none |  |
| uio_out[6] | comb./none |  |
| uio_out[7] | comb./none |  |
| uo_out[0] | 16.61 | 0.97 |
| uo_out[1] | 16.51 | 1.06 |
| uo_out[2] | 16.64 | 1.00 |
| uo_out[3] | 12.99 | 1.27 |
| uo_out[4] | 12.38 | 1.04 |
| uo_out[5] | 16.44 | 0.96 |
| uo_out[6] | 14.89 | 1.05 |
| uo_out[7] | 15.54 | 1.99 |
