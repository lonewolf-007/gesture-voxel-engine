import cv2
from vision.hand_tracker import HandTracker


class InputSystem:
    def __init__(self, camera_index=0):
        self.cap = cv2.VideoCapture(camera_index)
        self.hand_tracker = HandTracker()

    def read(self):
        """
        Returns:
            frame (BGR image)
            landmarks (list or None)
        """
        ret, frame = self.cap.read()
        if not ret:
            return None, None

        frame = cv2.flip(frame, 1)
        frame, landmarks = self.hand_tracker.process(frame)
        return frame, landmarks

    def release(self):
        self.cap.release()
