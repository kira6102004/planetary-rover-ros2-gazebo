import cv2
import math
import time
from pathlib import Path
import mediapipe as mp
import rclpy

from rclpy.node import Node
from geometry_msgs.msg import Twist
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


# ---------------- CONFIGURATION ----------------

CAMERA_INDEX = 0
MODEL_PATH = str(Path(__file__).resolve().parent / "hand_landmarker.task")

LINEAR_SPEED = 0.15       # metres/second
ANGULAR_SPEED = 0.4       # radians/second

TOPIC = "/model/planetary_rover/cmd_vel"


# ---------------- GESTURE CLASSIFIER ----------------

def distance(a, b):
    return math.sqrt(
        (a.x - b.x) ** 2 +
        (a.y - b.y) ** 2
    )


def classify_gesture(hand):
    wrist = hand[0]

    # Finger landmark indices:
    # Index: 8 tip, 6 PIP
    # Middle: 12 tip, 10 PIP
    # Ring: 16 tip, 14 PIP
    # Pinky: 20 tip, 18 PIP

    fingers = [
        (8, 6),
        (12, 10),
        (16, 14),
        (20, 18)
    ]

    extended = []

    for tip, pip in fingers:
        is_extended = (
            distance(wrist, hand[tip]) >
            distance(wrist, hand[pip]) * 1.15
        )
        extended.append(is_extended)

    thumb_tip = hand[4]
    thumb_ip = hand[3]

    thumb_down = thumb_tip.y > thumb_ip.y

    # Open palm
    if all(extended):
        return "FORWARD"

    # Four fingers curled + thumb pointing down
    if not any(extended) and thumb_down:
        return "REVERSE"

    # Closed fist
    if not any(extended):
        return "STOP"

    # Index finger only
    if extended[0] and not any(extended[1:]):
        index_tip = hand[8]
        index_mcp = hand[5]

        if index_tip.x < index_mcp.x - 0.08:
            return "TURN LEFT"

        if index_tip.x > index_mcp.x + 0.08:
            return "TURN RIGHT"

    return "UNKNOWN"


# ---------------- ROS 2 CONTROLLER ----------------

class RoverController(Node):

    def __init__(self):
        super().__init__("gesture_rover_controller")

        self.publisher = self.create_publisher(
            Twist,
            TOPIC,
            10
        )

    def execute_gesture(self, gesture):
        msg = Twist()

        if gesture == "FORWARD":
            msg.linear.x = LINEAR_SPEED

        elif gesture == "REVERSE":
            msg.linear.x = -LINEAR_SPEED

        elif gesture == "TURN LEFT":
            msg.angular.z = ANGULAR_SPEED

        elif gesture == "TURN RIGHT":
            msg.angular.z = -ANGULAR_SPEED

        elif gesture == "STOP":
            pass

        self.publisher.publish(msg)


# ---------------- MAIN PROGRAM ----------------

def main():

    rclpy.init()
    rover = RoverController()

    base_options = python.BaseOptions(
        model_asset_path=MODEL_PATH
    )

    options = vision.HandLandmarkerOptions(
        base_options=base_options,
        running_mode=vision.RunningMode.VIDEO,
        num_hands=1,
        min_hand_detection_confidence=0.6,
        min_hand_presence_confidence=0.6,
        min_tracking_confidence=0.6
    )

    detector = vision.HandLandmarker.create_from_options(options)

    camera = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_V4L2)
    camera.set(
        cv2.CAP_PROP_FOURCC,
        cv2.VideoWriter_fourcc(*"MJPG")
    )
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not camera.isOpened():
        print("ERROR: Could not open webcam.")
        detector.close()
        rover.destroy_node()
        rclpy.shutdown()
        return

    # Start safely with STOP until a gesture is recognized.
    last_gesture = "STOP"

    print("\nGesture Rover Controller Started")
    print("Open palm     : FORWARD")
    print("Closed fist    : STOP")
    print("Thumbs down    : REVERSE")
    print("Index left     : TURN LEFT")
    print("Index right    : TURN RIGHT")
    print("Press Q to exit.\n")

    try:
        while rclpy.ok():

            success, frame = camera.read()

            if not success:
                continue

            # Mirror image so left/right feel natural.
            frame = cv2.flip(frame, 1)

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb
            )

            timestamp = int(time.monotonic() * 1000)

            result = detector.detect_for_video(
                mp_image,
                timestamp
            )

            if result.hand_landmarks:
                hand = result.hand_landmarks[0]
                detected = classify_gesture(hand)

                # Change command only for a recognized gesture.
                if detected != "UNKNOWN":
                    last_gesture = detected

                # Draw hand landmarks.
                for landmark in hand:
                    px = int(landmark.x * frame.shape[1])
                    py = int(landmark.y * frame.shape[0])
                    cv2.circle(frame, (px, py), 4, (0, 255, 0), -1)

            # No hand or UNKNOWN gesture:
            # retain and continue the previous command.
            rover.execute_gesture(last_gesture)

            rclpy.spin_once(rover, timeout_sec=0.0)

            cv2.putText(
                frame,
                "COMMAND: " + last_gesture,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2
            )

            cv2.imshow("Planetary Rover Gesture Control", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except KeyboardInterrupt:
        pass

    finally:
        # Send a final stop command when exiting the controller.
        for _ in range(5):
            rover.execute_gesture("STOP")
            rclpy.spin_once(rover, timeout_sec=0.01)
            time.sleep(0.02)

        camera.release()
        cv2.destroyAllWindows()
        detector.close()
        rover.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()

        print("Gesture controller closed.")


if __name__ == "__main__":
    main()
