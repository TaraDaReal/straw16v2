
from emulation.faults import SegFault


class IMU:

    def __init__(self, size):
        self.memory = [0 & 0xFFFF] * size
        self.size = size

    def read(self, addr):
        if (addr < 0) or (addr > self.size):
            raise SegFault()
        
        return self.memory[addr]
    
    def write(self, addr, dat):
        if (addr < 0) or (addr > self.size):
            raise SegFault()
        
        self.memory[addr] = (dat & 0xFFFF)