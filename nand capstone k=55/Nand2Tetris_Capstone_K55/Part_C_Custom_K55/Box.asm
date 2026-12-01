// Part C — Custom Box for K = 55
// Start row: 55
// Height: 20 rows
// Width: 64 pixels = 4 screen words
// Black while the keyboard key is pressed; clear otherwise.

@18144
D=A
@addr
M=D
@20
D=A
@rows
M=D

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JNE

    // Clear 4 words
    @addr
    A=M
    M=0
    @addr
    M=M+1
    @addr
    A=M
    M=0
    @addr
    M=M+1
    @addr
    A=M
    M=0
    @addr
    M=M+1
    @addr
    A=M
    M=0
    @NEXT
    0;JMP

(DRAW)
    @addr
    A=M
    M=-1
    @addr
    M=M+1
    @addr
    A=M
    M=-1
    @addr
    M=M+1
    @addr
    A=M
    M=-1
    @addr
    M=M+1
    @addr
    A=M
    M=-1

(NEXT)
    @addr
    M=M+1
    @28
    D=A
    @addr
    M=D+M
    @rows
    M=M-1
    @rows
    D=M
    @END
    D;JLE
    @LOOP
    0;JMP

(END)
    @END
    0;JMP
