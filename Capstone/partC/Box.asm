(LOOP)
    @KBD
    D=M
    @DRAW
    D;JNE

    @CLEAR
    0;JMP

(DRAW)
    @18528
   D=A
    @R13
    M=D

    @20
    D=A
    @R14
    M=D

(DRAW_LOOP)
    @R13
    A=M
    M=-1

    @R13
    A=M+1
    M=-1

    @R13
    A=M+1
    A=A+1
    M=-1
    A=A+1
    M=-1

    @R13
    D=M
    @32
    D=D+A
    @R13
    M=D

    @R14
    MD=M-1
    @DRAW_LOOP
    D;JGT

    @LOOP
    0;JMP

(CLEAR)
    @18528
    D=A
    @R13
    M=D

    @20
    D=A
    @R14
    M=D

(CLEAR_LOOP)
    @R13
    A=M
    M=0

    @R13
    A=M+1
    M=0

    @R13
    A=M+1
    A=A+1
    M=0
    A=A+1
    M=0

    @R13
    D=M
    @32
    D=D+A
    @R13
    M=D

    @R14
    MD=M-1
    @CLEAR_LOOP
    D;JGT

    @LOOP
    0;JMP
 