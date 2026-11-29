module my_controller (
    input  logic        clk,
    input  logic        rst_n,
    input  logic        start,

    input  logic signed [2:0] a_val,   // από τα pins (ποιο bit-range είναι a και ποιο b το ορίζεις στο top)
    input  logic signed [2:0] b_val,

    output logic        clear,
    output logic signed [2:0] a_row0, a_row1, b_col0, b_col1,
    output logic        a_row0_valid, a_row1_valid, b_col0_valid, b_col1_valid,
    output logic        done
);


    // Μετρητής κύκλων: 0 = αναμονή, 1 = clear, 2..5 = κύκλοι δεδομένων, 6 = αναμονή, 7 = έτοιμο
    logic [2:0] cnt;

    // 1. Μετρητής (μνήμη με always_ff)
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            cnt <= 3'd0;
        end else if (cnt == 3'd0) begin
            if (start)
                cnt <= 3'd1;
        end else if (cnt < 3'd7) begin
            cnt <= cnt + 3'd1;
        end else begin
            // Στο 3'd7: αν ξαναπατηθεί start, ξεκινάει από την αρχή
            if (start)
                cnt <= 3'd1;
        end
    end

    // 2. Έξοδοι ανάλογα με τον μετρητή (always_comb)
    always_comb begin
        // Προεπιλογές (όλα κλειστά / μηδέν)
        clear        = 1'b0;
        done         = 1'b0;

        a_row0       = '0;
        a_row1       = '0;
        b_col0       = '0;
        b_col1       = '0;

        a_row0_valid = 1'b0;
        a_row1_valid = 1'b0;
        b_col0_valid = 1'b0;
        b_col1_valid = 1'b0;

        case (cnt)
            3'd1: begin
                clear = 1'b1; // Κύκλος 0: καθαρισμός των acc
            end
            3'd2: begin
                clear = 1'b0;  //περιττο
                // Κύκλος 1: a00, b00 -> PE00
                a_row0       = a_val;
                a_row0_valid = 1'b1;
                b_col0       = b_val;
                b_col0_valid = 1'b1;
            end

            3'd3: begin
                // Κύκλος 2: a10 -> PE10, b01 -> PE01
                a_row1       = a_val;
                a_row1_valid = 1'b1;
                b_col1       = b_val;
                b_col1_valid = 1'b1;
            end

            3'd4: begin
                // Κύκλος 3: a01, b10 -> PE00
                a_row0       = a_val;
                a_row0_valid = 1'b1;
                b_col0       = b_val;
                b_col0_valid = 1'b1;
            end

            3'd5: begin
                // Κύκλος 4: a11 -> PE10, b11 -> PE01
                a_row1       = a_val;
                a_row1_valid = 1'b1;
                b_col1       = b_val;
                b_col1_valid = 1'b1;
            end

            3'd6: begin
                // Κύκλος 5: τίποτα, περιμένουμε να ολοκληρωθει και το PE11 που θα γινει στην επομενη ακμη
            end

            3'd7: begin
                // Κύκλος 6: τέλος
                done = 1'b1;
            end

            default: begin
                // Τίποτα επιπλέον
            end
        endcase
    end

endmodule