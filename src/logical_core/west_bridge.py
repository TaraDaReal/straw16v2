

class WestBridge():
    def __init__(self, eastbridge):
        self.eastbridge = eastbridge
        self.data = 0

    def write(self, addr, dat):
        self.eastbridge.write(addr, dat)
        self.data = self.eastbridge.request()

    def read(self):
        return self.data

    