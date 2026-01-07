class GestureClassifier:
    def __init__(self):
        self.tip_ids = [4, 8, 12, 16, 20]

    def fingers_up(self, lm):
        if len(lm) < 21:
            return []

        fingers = []
        fingers.append(lm[4][0] > lm[3][0])  # thumb
        for tip in self.tip_ids[1:]:
            fingers.append(lm[tip][1] < lm[tip - 2][1])

        return fingers

    def classify(self, lm):
        fingers = self.fingers_up(lm)

        if fingers == [1,1,1,1,1]:
            return "OPEN_PALM"
        if fingers == [0,0,0,0,0]:
            return "FIST"
        if fingers == [0,1,0,0,0]:
            return "INDEX"
        if fingers == [0,1,1,0,0]:
            return "TWO_FINGER"
        if fingers == [1,1,0,0,0]:
            return "PINCH"

        return "UNKNOWN"
