import cv2
import mediapipe as mp
import numpy as np

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
    max_num_hands=1
)
mp_draw = mp.solutions.drawing_utils

# Camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera not opened")
    exit()

# Variables
prev_x, prev_y = 0, 0
canvas = None

# Colors (BGR)
colors = [(255,0,0), (0,255,0), (0,0,255), (0,255,255)]
current_color = (255,0,0)

# Window
cv2.namedWindow("Air Writing", cv2.WINDOW_NORMAL)

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)

    if canvas is None:
        canvas = np.zeros_like(frame)

    # 🎨 Draw color boxes
    for i, color in enumerate(colors):
        cv2.rectangle(frame, (i*100, 0), (i*100+100, 100), color, -1)

    # 🧽 Clear button
    cv2.rectangle(frame, (500, 0), (640, 100), (0,0,0), -1)
    cv2.putText(frame, "CLEAR", (510, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

    # Process hand
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:

            h, w, c = frame.shape

            x1 = int(handLms.landmark[8].x * w)
            y1 = int(handLms.landmark[8].y * h)

            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

            # 🧽 Clear button logic
            if 500 < x1 < 640 and y1 < 100:
                canvas = np.zeros_like(frame)

            # 🎨 Safe color selection (FIXED)
            elif y1 < 100:
                for i in range(len(colors)):
                    if i*100 < x1 < (i+1)*100:
                        current_color = colors[i]

            # ✍️ Drawing mode (index finger up)
            elif handLms.landmark[8].y < handLms.landmark[6].y:

                if prev_x == 0 and prev_y == 0:
                    prev_x, prev_y = x1, y1

                cv2.line(canvas, (prev_x, prev_y), (x1, y1), current_color, 6)

                prev_x, prev_y = x1, y1

            else:
                prev_x, prev_y = 0, 0

    # Merge canvas
    frame = cv2.add(frame, canvas)

    cv2.imshow("Air Writing", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()