from collections import deque

class GestureSmoother:
    def __init__(self, window=7):
        self.window = window
        self.buffer = deque(maxlen=window)

    def update(self, gesture):
        self.buffer.append(gesture)
        return max(set(self.buffer), key=self.buffer.count)
