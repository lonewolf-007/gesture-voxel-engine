class ColorPalette:
    def __init__(self):
        self.colors = [
            (255, 0, 0),
            (0, 255, 0),
            (0, 0, 255),
            (255, 255, 0),
            (255, 0, 255),
            (0, 255, 255)
        ]
        self.index = 0

    def next(self):
        self.index = (self.index + 1) % len(self.colors)
        return self.colors[self.index]
