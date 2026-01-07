import time


class GestureEvent:
    ENTER = "ENTER"
    HOLD = "HOLD"
    EXIT = "EXIT"


class GestureSystem:
    def __init__(self, hold_time=0.4):
        self.current_gesture = None
        self.last_gesture = None
        self.state = None
        self.start_time = 0
        self.hold_time = hold_time

    def update(self, gesture):
        """
        Input: gesture (string)
        Output: (gesture, event) or (None, None)
        """

        now = time.time()

        # No gesture
        if gesture == "NONE":
            if self.current_gesture:
                g = self.current_gesture
                self.current_gesture = None
                self.state = None
                return g, GestureEvent.EXIT
            return None, None

        # New gesture detected
        if gesture != self.current_gesture:
            self.current_gesture = gesture
            self.start_time = now
            self.state = GestureEvent.ENTER
            return gesture, GestureEvent.ENTER

        # Same gesture held
        if now - self.start_time >= self.hold_time:
            self.state = GestureEvent.HOLD
            return gesture, GestureEvent.HOLD

        return None, None
