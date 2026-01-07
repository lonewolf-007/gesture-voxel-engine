import cv2
import mediapipe as mp

class HandTracker:
    def __init__(self, detection_conf=0.7, tracking_conf=0.6):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            min_detection_confidence=detection_conf,
            min_tracking_confidence=tracking_conf
        )
        self.drawer = mp.solutions.drawing_utils

    def process(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb)

        landmarks = []
        if result.multi_hand_landmarks:
            for hand in result.multi_hand_landmarks:
                self.drawer.draw_landmarks(
                    frame, hand, self.mp_hands.HAND_CONNECTIONS
                )
                for lm in hand.landmark:
                    landmarks.append((lm.x, lm.y, lm.z))

        return frame, landmarks
