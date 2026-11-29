/*
 * Copyright (c) 2024 Your Name
 * SPDX-License-Identifier: Apache-2.0
 *
 * TPU 2x2 - systolic array 2x2, signed 3-bit
 * Top module για Tiny Tapeout: tt_um_tpu_2x2
 *
 * Pins:
 *   ui_in[0]     start
 *   ui_in[2:1]   read_sel  (00=C00, 01=C01, 10=C10, 11=C11)
 *   uio_in[2:0]  a (signed 3-bit)
 *   uio_in[5:3]  b (signed 3-bit)
 *   uo_out[6:0]  c (signed 7-bit, το επιλεγμένο στοιχείο)
 *   uo_out[7]    done
 *
 * Πρωτόκολλο: ανεβάζεις start για 1 κύκλο (ακμή). Από τον επόμενο κύκλο:
 *   +1: clear (τα a/b αγνοούνται)
 *   +2: a=A00, b=B00
 *   +3: a=A10, b=B01
 *   +4: a=A01, b=B10
 *   +5: a=A11, b=B11
 *   +6: αναμονή
 *   +7: done=1, τα αποτελέσματα διαβάζονται με read_sel
 */

`default_nettype none

module tt_um_tpu_2x2 (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

    // ---------------- Είσοδοι ----------------
    wire signed [2:0] a_val    = uio_in[2:0];
    wire signed [2:0] b_val    = uio_in[5:3];
    wire        [1:0] read_sel = ui_in[2:1];

    // Ανίχνευση ανερχόμενης ακμής του start (ώστε αν μείνει ψηλά να μην ξαναξεκινάει)
    logic start_q;
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) start_q <= 1'b0;
        else        start_q <= ui_in[0];
    end
    wire start_pulse = ui_in[0] & ~start_q;

    // ---------------- Controller ----------------
    wire clear, done;
    wire signed [2:0] a_row0, a_row1, b_col0, b_col1;
    wire a_row0_valid, a_row1_valid, b_col0_valid, b_col1_valid;

    my_controller ctrl (
        .clk          (clk),
        .rst_n        (rst_n),
        .start        (start_pulse),
        .a_val        (a_val),
        .b_val        (b_val),
        .clear        (clear),
        .a_row0       (a_row0),
        .a_row1       (a_row1),
        .b_col0       (b_col0),
        .b_col1       (b_col1),
        .a_row0_valid (a_row0_valid),
        .a_row1_valid (a_row1_valid),
        .b_col0_valid (b_col0_valid),
        .b_col1_valid (b_col1_valid),
        .done         (done)
    );

    // ---------------- Systolic array ----------------
    wire signed [6:0] acc00, acc01, acc10, acc11;

    my_array arr (
        .clk          (clk),
        .rst_n        (rst_n),
        .clear        (clear),
        .a_row0       (a_row0),
        .a_row1       (a_row1),
        .b_col0       (b_col0),
        .b_col1       (b_col1),
        .a_row0_valid (a_row0_valid),
        .a_row1_valid (a_row1_valid),
        .b_col0_valid (b_col0_valid),
        .b_col1_valid (b_col1_valid),
        .acc00        (acc00),
        .acc01        (acc01),
        .acc10        (acc10),
        .acc11        (acc11)
    );

    // ---------------- Επιλογή εξόδου ----------------
    logic [6:0] c_sel;
    always_comb begin
        case (read_sel)
            2'd0:    c_sel = acc00;
            2'd1:    c_sel = acc01;
            2'd2:    c_sel = acc10;
            default: c_sel = acc11;
        endcase
    end

    // All output pins must be assigned. If not used, assign to 0.
    assign uo_out  = {done, c_sel};
    assign uio_out = 8'h00;
    assign uio_oe  = 8'h00;   // όλα τα uio είναι είσοδοι

    // List all unused inputs to prevent warnings
    wire _unused = &{ena, ui_in[7:3], uio_in[7:6], 1'b0};

endmodule