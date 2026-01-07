class Cursor3D:
    def __init__(self, size=20):
        self.x = size // 2
        self.y = size // 2
        self.z = size // 2
        self.size = size

    def move(self, dx=0, dy=0, dz=0):
        self.x = min(max(self.x + dx, 0), self.size - 1)
        self.y = min(max(self.y + dy, 0), self.size - 1)
        self.z = min(max(self.z + dz, 0), self.size - 1)

    def position(self):
        return (self.x, self.y, self.z)
