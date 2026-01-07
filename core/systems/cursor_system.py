class CursorSystem:
    def __init__(self, cursor):
        self.cursor = cursor

    def update_xy_from_normalized(self, x_norm, y_norm):
        """
        x_norm, y_norm: 0.0 – 1.0 (camera normalized)
        """
        size = self.cursor.size
        self.cursor.x = int(x_norm * (size - 1))
        self.cursor.y = int(y_norm * (size - 1))

    def update_depth(self, dz):
        self.cursor.move(dz=dz)

    def position(self):
        return self.cursor.position()
