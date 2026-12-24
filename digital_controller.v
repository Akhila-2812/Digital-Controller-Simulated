
module digital_controller (
    input ENABLE,
    input START,
    input STOP,
    input FAULT,

    output RUN,
    output ALARM,
    output READY,
    output reg [1:0] STATUS
);

assign RUN = ENABLE & START & ~STOP & ~FAULT;

assign ALARM = FAULT;

assign READY = ENABLE & ~RUN & ~FAULT;

always @(*) begin
    if (FAULT)
        STATUS = 2'b11;
    else if (!ENABLE)
        STATUS = 2'b00;
    else if (RUN)
        STATUS = 2'b10;
    else
        STATUS = 2'b01;
end

endmodule
