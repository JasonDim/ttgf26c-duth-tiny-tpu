module my_array (
    input  logic              clk,
    input  logic              rst_n,
    input  logic              clear,

    // TODO: οι 4 εξωτερικές είσοδοι δεδομένων (a_row0, a_row1, b_col0, b_col1), με τα valid τους
    input  logic signed [2:0] a_row0,
    input  logic signed [2:0] a_row1,
    input  logic signed [2:0] b_col0,
    input  logic signed [2:0] b_col1,
    input  logic              a_row0_valid,
    input  logic              a_row1_valid,
    input  logic              b_col0_valid,
    input  logic              b_col1_valid,
    // TODO: οι 4 έξοδοι acc (7 bit signed)
    output logic signed [6:0] acc00,
    output logic signed [6:0] acc01,
    output logic signed [6:0] acc10,
    output logic signed [6:0] acc11
);

    // εσωτερικά καλώδια (4 δεδομένα + 4 valid), με δικά μου ονόματα
    logic signed [2:0] katheta_1, katheta_2, orizontia_1, orizontia_2;
    logic katheta_1_valid, katheta_2_valid, orizontia_1_valid, orizontia_2_valid;

    my_pe pe00 (
        .clk         (clk),               // αριστερά: θύρα του my_pe | δεξιά: σήμα του my_array
        .rst_n       (rst_n),
        .clear       (clear),
        .a_in        (a_row0),        // εξωτερικό
        .a_in_valid  (a_row0_valid),
        .b_in        (b_col0),        // εξωτερικό
        .b_in_valid  (b_col0_valid),
        .acc_out     (acc00),
        .a_out       (orizontia_1),       //  πάει στο PE01
        .a_out_valid (orizontia_1_valid),
        .b_out       (katheta_1),       //  πάει στο PE10
        .b_out_valid (katheta_1_valid)
    );

    my_pe pe01 (
        .clk         (clk),               // αριστερά: θύρα του my_pe | δεξιά: σήμα του my_array
        .rst_n       (rst_n),
        .clear       (clear),
        .a_in        (orizontia_1),       // γειτονικό
        .a_in_valid  (orizontia_1_valid),
        .b_in        (b_col1),        // εξωτερικό
        .b_in_valid  (b_col1_valid),
        .acc_out     (acc01),
        .a_out       (),         
        .a_out_valid (),
        .b_out       (katheta_2),       //  πάει στο PE11
        .b_out_valid (katheta_2_valid)
    );

    my_pe pe10 (
        .clk         (clk),               // αριστερά: θύρα του my_pe | δεξιά: σήμα του my_array
        .rst_n       (rst_n),
        .clear       (clear),
        .a_in        (a_row1),        // εξωτερικό
        .a_in_valid  (a_row1_valid),
        .b_in        (katheta_1),        // γειτονικό
        .b_in_valid  (katheta_1_valid),
        .acc_out     (acc10),
        .a_out       (orizontia_2),       //  πάει στο PE11
        .a_out_valid (orizontia_2_valid),
        .b_out       (),           
        .b_out_valid ()

    );

    my_pe pe11 (
        .clk         (clk),               // αριστερά: θύρα του my_pe | δεξιά: σήμα του my_array
        .rst_n       (rst_n),
        .clear       (clear),
        .a_in        (orizontia_2),        // γειτονικό
        .a_in_valid  (orizontia_2_valid),
        .b_in        (katheta_2),        // γειτονικό
        .b_in_valid  (katheta_2_valid),
        .acc_out     (acc11),
        .a_out       (),       
        .a_out_valid (),
        .b_out       (),           
        .b_out_valid ()

    );

endmodule