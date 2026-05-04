
class SegFault(Exception):
    
    def __str__(self):
        return "Segmentation fault!"