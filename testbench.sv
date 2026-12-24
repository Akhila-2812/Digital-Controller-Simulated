
module testbench;

reg ENABLE, START, STOP, FAULT;
wire RUN, ALARM, READY;
wire [1:0] STATUS;

digital_controller uut (
    .ENABLE(ENABLE),
    .START(START),
    .STOP(STOP),
    .FAULT(FAULT),
    .RUN(RUN),
    .ALARM(ALARM),
    .READY(READY),
    .STATUS(STATUS)
);

initial begin
    $display("DIGITAL CONTROLLER VERILOG TEST");
    $display("--------------------------------");

    // Test 1: Normal running
    ENABLE=1; START=1; STOP=0; FAULT=0;
    #10;
    $display("RUN=%b ALARM=%b READY=%b STATUS=%b",
             RUN, ALARM, READY, STATUS);

    // Test 2: Stop condition
    ENABLE=1; START=1; STOP=1; FAULT=0;
    #10;
    $display("RUN=%b ALARM=%b READY=%b STATUS=%b",
             RUN, ALARM, READY, STATUS);

    // Test 3: Fault condition
    ENABLE=1; START=1; STOP=0; FAULT=1;
    #10;
    $display("RUN=%b ALARM=%b READY=%b STATUS=%b",
             RUN, ALARM, READY, STATUS);

    // Test 4: Disabled condition
    ENABLE=0; START=1; STOP=0; FAULT=0;
    #10;
    $display("RUN=%b ALARM=%b READY=%b STATUS=%b",
             RUN, ALARM, READY, STATUS);

    $display("--------------------------------");
    $display("SIMULATION COMPLETED");

    $finish;
end

endmodule
