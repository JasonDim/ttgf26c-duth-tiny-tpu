module my_pe (

    //=====INPUT===============
    input  logic        clk,
    input  logic        rst_n,
    input  logic        clear,

    input  logic signed [2:0] a_in,
    input  logic        a_in_valid,
    input  logic signed [2:0] b_in,
    input  logic        b_in_valid,


    //=====OUTPUT==============
    output logic signed [6:0] acc_out,

    output logic signed [2:0] a_out,
    output logic        a_out_valid,
    output logic signed [2:0] b_out,
    output logic        b_out_valid


);


    always_ff @(posedge clk) begin
        if (!rst_n) begin
            a_out <= 0;
            a_out_valid <= 0;
            b_out <= 0;
            b_out_valid <= 0;
            acc_out <= 0;
        end else begin
            //dioti alliws tha emenan gia panta 1
            a_out_valid <= 0;
            b_out_valid <= 0;

            //sthn prwth akmh pasaroun eksw tis times gia tous geitones ama einai valid
            if (a_in_valid && b_in_valid) begin
                //επειδη το βαζω εδω πριν το clear , αμα clear 1 τοτε θα το σβησει και δεν θα το προσθεσει στο acc_out
                acc_out <= acc_out + (a_in * b_in);
            end

            if (clear) begin
                //δεν θελω να συνεχιζει η ροη στους γειτονες, με clear ξεκιναω καινουργια πραξη απο την αρχη
                acc_out <= 0;
                a_out <= 0;
                a_out_valid <= 0;
                b_out <= 0;
                b_out_valid <= 0;

            end else begin
                if (a_in_valid) begin
                    a_out <= a_in;
                    a_out_valid <= a_in_valid;
                end
                if (b_in_valid) begin
                    b_out <= b_in;
                    b_out_valid <= b_in_valid;
                end 
            end
           
        end
    end





endmodule
