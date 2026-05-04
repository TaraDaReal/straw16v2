
import opcode

from emulation.faults import SegFault
from logical_core.imu import IMU
from logical_core.west_bridge import WestBridge
from emulation.enums import OpCode


class CoreUnit():

    def __init__(self, imu, west_bridge):
        self.imu: IMU = imu
        self.wb: WestBridge = west_bridge

        self.flags = {
            "Z": 0,
            "N": 0,
        }

        self.registers = {
            0x00: 0x0000, # AX
            0x10: 0x0000, # BX
            0x20: 0x0000, # CX
            0x30: 0x0000  # DX
        }

        self.running = True

        self.pc = 0x00


        self.instr = 0x00
        self.a = 0x00
        self.b = 0x00


    def u16(self, val): return val & 0xFFFF

    def s16(self, val):
        val &= 0xFFFF

        return (val ^ 0x8000) - 0x8000


    def fetch(self):
        self.pc += 1
        return self.imu.read(self.pc - 1) & 0xFFFF
    
    def decode(self, vh, vl):
        '''
        Instruction format:

         vh   vl
        IIAA BBBB (2 bytes each)
        '''


        self.instr = (vh >> 8) & 0xFF
        self.a = vh & 0xFF
        self.b = vl & 0xFFFF

    def execute(self):
        try:
            match self.instr:
                case OpCode.READIS:
                    self.registers[self.a] = self.u16(self.imu.read(self.b))

                case OpCode.READIR:
                    self.registers[self.a] = self.u16(self.imu.read(self.registers[self.b]))

                case OpCode.READB:
                    self.registers[self.a] = self.u16(self.wb.read())
        
        except:
            raise SegFault()
        