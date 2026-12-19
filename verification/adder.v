`timescale 1ns/1ps
`default_nettype none

// Boolean reference for the A23 circuit. The XOR operator models the
// cell's intended logic only. There are no device or path delays here.
module hybrid_full_adder (
    input  wire a, b, cin,
    output wire sum, cout
);
    wire propagate = a ^ b;
    wire generate_carry = a & b;
    assign sum = propagate ^ cin;
    assign cout = generate_carry | (propagate & cin);
endmodule

module adder16 (
    input  wire [15:0] a, b,
    input  wire cin,
    output wire [15:0] sum,
    output wire cout
);
    wire [16:0] carry;
    assign carry[0] = cin;
    genvar i;
    generate
        for (i = 0; i < 16; i = i + 1) begin : stages
            hybrid_full_adder fa(
                .a(a[i]), .b(b[i]), .cin(carry[i]),
                .sum(sum[i]), .cout(carry[i+1])
            );
        end
    endgenerate
    assign cout = carry[16];
endmodule

`default_nettype wire
