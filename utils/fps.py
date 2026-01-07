import time

class FPSCounter:
    def __init__(self):
        self.last = time.time()
        self.fps = 0

    def update(self):
        now = time.time()
        self.fps = int(1 / (now - self.last))
        self.last = now
        return self.fps
