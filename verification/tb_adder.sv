`timescale 1ns/1ps
`default_nettype none

module tb_adder;
    logic [15:0] a, b;
    logic cin;
    wire [15:0] sum;
    wire cout, s1, c1;
    integer checks = 0;
    integer i;
    reg [31:0] state = 32'hA23C_0616;

    hybrid_full_adder one(a[0], b[0], cin, s1, c1);
    adder16 dut(a, b, cin, sum, cout);

    // Use explicit zero extension so overflow is retained in the oracle.
    task automatic verify(input [15:0] x, y, input bit ci);
        reg [16:0] expected;
        begin
            a = x;
            b = y;
            cin = ci;
            expected = {1'b0, x} + {1'b0, y} + ci;
            #1;
            if ({cout, sum} !== expected)
                $fatal(1, "A=%h B=%h Cin=%b got %h expected %h",
                       a, b, cin, {cout, sum}, expected);
            checks = checks + 1;
        end
    endtask

    // Fixed seed and shift operations make the stimulus repeatable.
    function automatic [31:0] next_word(input [31:0] x);
        begin
            x = x ^ (x << 13);
            x = x ^ (x >> 17);
            next_word = x ^ (x << 5);
        end
    endfunction

    initial begin
        for (i = 0; i < 8; i = i + 1) begin
            {a[0], b[0], cin} = i[2:0];
            #1;
            if ({c1, s1} !== ({1'b0, a[0]} + {1'b0, b[0]} + cin))
                $fatal(1, "One-bit mismatch at input %b", i[2:0]);
        end
        $display("PASS all 8 one-bit cases");
        // Table 3.3, assuming Cin = 0.
        verify(16'h0000, 16'h0000, 0);
        verify(16'h0001, 16'h0001, 0);
        verify(16'h00FF, 16'h0001, 0);
        verify(16'hFFFF, 16'h0001, 0);
        // Other three distinct stimuli visible in the 100 ns capture.
        verify(16'h5555, 16'h5555, 1);
        verify(16'hFFFF, 16'hFFFF, 1);
        verify(16'hAAAA, 16'hAAAA, 0);
        // Hold every propagate bit high and toggle carry-in.
        verify(16'hAAAA, 16'h5555, 0);
        verify(16'hAAAA, 16'h5555, 1);
        verify(16'h7FFF, 16'h0001, 0);
        for (i = 0; i < 10000; i = i + 1) begin
            state = next_word(state);
            verify(state[31:16], state[15:0], i[0]);
        end
        $display("PASS %0d 16-bit checks including carry-out", checks);
        $finish;
    end
endmodule

`default_nettype wire
