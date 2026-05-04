
from enum import Enum


class OpCode(Enum):
    READ     = 0x10
    READIS   = 0x11
    READIR   = 0x12
    READB    = 0x13

    WRITE    = 0x20
    WRITEIS  = 0x21
    WRITEIR  = 0x22
    WRITEBS  = 0x23
    WRITEBR  = 0x24
    WRITEISI = 0x25
    WRTIEBSI = 0x26

    SWITCH   = 0x30
    MOV      = 0x31
    MOVI     = 0x32

    ADD      = 0x40
    ADDI     = 0x41
    SUB      = 0x45
    SUBI     = 0x46

    CZ       = 0x50
    CZO      = 0x51
    CZOI     = 0x52
    JMP      = 0x53
    JZ       = 0x54
    JNZ      = 0x55
    JN       = 0x56
    JNN      = 0x57