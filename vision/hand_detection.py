import cv2
import mediapipe as mp
import time
import math

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# MediaPipe configuration
options = vision.HandLandmarkerOptions(
    base_options=python.BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.6,
    min_hand_presence_confidence=0.6,
    min_tracking_confidence=0.6
)

connections = [
    (0,1),(1,2),(2,3),(3,4),
    (0,5),(5,6),(6,7),(7,8),
    (5,9),(9,10),(10,11),(11,12),
    (9,13),(13,14),(14,15),(15,16),
    (13,17),(17,18),(18,19),(19,20),
    (0,17)
]

def distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)

def classify(hand):

    wrist = hand[0]

    # Finger extension based on distance from wrist.
    index = distance(hand[8], wrist) > distance(hand[6], wrist) * 1.12
    middle = distance(hand[12], wrist) > distance(hand[10], wrist) * 1.12
    ring = distance(hand[16], wrist) > distance(hand[14], wrist) * 1.12
    pinky = distance(hand[20], wrist) > distance(hand[18], wrist) * 1.12

    four_extended = index and middle and ring and pinky
    four_curled = not index and not middle and not ring and not pinky

    # OPEN PALM = FORWARD
    if four_extended:
        return "FORWARD"

    # THUMBS DOWN = REVERSE
    if four_curled and hand[4].y > hand[3].y + 0.04:
        return "REVERSE"

    # CLOSED FIST = STOP
    if four_curled:
        return "STOP"

    # INDEX FINGER ONLY = LEFT / RIGHT
    if index and not middle and not ring and not pinky:

        dx = hand[8].x - hand[5].x
        dy = hand[8].y - hand[5].y

        if abs(dx) > abs(dy) * 1.2:
            if dx < 0:
                return "TURN LEFT"
            return "TURN RIGHT"

    return "UNKNOWN"


# Camera setup
cap = cv2.VideoCapture(0, cv2.CAP_V4L2)

cap.set(cv2.CAP_PROP_FOURCC,
        cv2.VideoWriter_fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    raise RuntimeError("Camera unavailable")

print("Planetary Rover Gesture Recognition Started")

start = time.monotonic()

try:
    with vision.HandLandmarker.create_from_options(options) as detector:

        while True:
            success, frame = cap.read()

            if not success:
                print("Camera frame unavailable")
                break

            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb
            )

            timestamp = int((time.monotonic() - start) * 1000)
            result = detector.detect_for_video(image, timestamp)

            gesture = "NO HAND"

            if result.hand_landmarks:
                hand = result.hand_landmarks[0]
                gesture = classify(hand)

                h, w, _ = frame.shape
                points = []

                for landmark in hand:
                    x = int(landmark.x * w)
                    y = int(landmark.y * h)
                    points.append((x, y))

                    cv2.circle(frame, (x, y), 5, (0, 0, 255), -1)

                for a, b in connections:
                    cv2.line(
                        frame, points[a], points[b],
                        (0, 255, 0), 2
                    )

            cv2.rectangle(frame, (0, 0), (640, 70), (30, 30, 30), -1)

            cv2.putText(
                frame, "GESTURE: " + gesture,
                (15, 45), cv2.FONT_HERSHEY_SIMPLEX,
                0.85, (0, 255, 0), 2
            )

            cv2.imshow("Planetary Rover Gesture Control", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

finally:
    cap.release()
    cv2.destroyAllWindows()
    print("Gesture recognition stopped.")
