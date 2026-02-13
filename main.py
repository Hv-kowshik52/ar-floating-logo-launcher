import cv2
import mediapipe as mp
import os
import math
import time
import numpy as np

# ----------------------------
# MediaPipe Setup
# ----------------------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

cooldown = 2
last_open_time = 0
pulse_time = 0

# ----------------------------
# App Launch Function
# ----------------------------
def open_app(name):
    if name == "Chrome":
        os.system("start chrome")
    elif name == "Notepad":
        os.system("start notepad")
    elif name == "Calculator":
        os.system("start calc")

# ----------------------------
# Futuristic Circular Hologram Icon
# ----------------------------
def draw_holo_icon(frame, center, base_size, color, label, hover=False):
    x, y = center

    # Floating animation
    float_offset = int(8 * math.sin(pulse_time))
    y = y + float_offset

    size = base_size
    if hover:
        size = int(base_size * 1.25)

    # Glow pulse effect
    glow_radius = int(size * (1.4 + 0.1 * math.sin(pulse_time * 3)))
    cv2.circle(frame, (x, y), glow_radius, color, 2)

    # Main circle
    cv2.circle(frame, (x, y), size, color, 2)

    # Inner transparent fill
    overlay = frame.copy()
    cv2.circle(overlay, (x, y), size-4, color, -1)
    cv2.addWeighted(overlay, 0.15, frame, 0.85, 0, frame)

    # Label
    cv2.putText(frame, label,
                (x - 20, y + 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2)

    return size, y

# ----------------------------
# Main Loop
# ----------------------------
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    current_time = time.time()
    pulse_time += 0.05

    # Futuristic floating positions
    positions = {
        "Chrome": (w - 140, 180),
        "Notepad": (w - 140, 350),
        "Calculator": (w - 140, 520)
    }

    colors = {
        "Chrome": (0, 150, 255),
        "Notepad": (0, 255, 0),
        "Calculator": (255, 200, 0)
    }

    hover_app = None
    ix = iy = 0
    distance = 100

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            index = hand_landmarks.landmark[8]
            thumb = hand_landmarks.landmark[4]

            ix, iy = int(index.x * w), int(index.y * h)
            tx, ty = int(thumb.x * w), int(thumb.y * h)

            cv2.circle(frame, (ix, iy), 6, (0, 255, 0), -1)
            distance = math.hypot(ix - tx, iy - ty)

    # Draw futuristic icons
    for app, center in positions.items():
        size, adjusted_y = draw_holo_icon(
            frame,
            center,
            40,
            colors[app],
            app[0:2],
            hover=False
        )

        x, y = center
        float_y = adjusted_y

        if abs(ix - x) < size and abs(iy - float_y) < size:
            hover_app = app
            size, adjusted_y = draw_holo_icon(
                frame,
                center,
                40,
                colors[app],
                app[0:2],
                hover=True
            )

            if distance < 35 and (current_time - last_open_time) > cooldown:
                open_app(app)
                last_open_time = current_time

    cv2.imshow("Futuristic AR Launcher", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
