import cv2
import numpy as np
import os

# Create icons folder
os.makedirs("icons", exist_ok=True)

def create_icon(text, bg_color, filename):
    img = np.zeros((200, 200, 3), dtype=np.uint8)
    img[:] = bg_color

    # Draw circle background
    cv2.circle(img, (100, 100), 80, (255, 255, 255), -1)

    # Put text
    cv2.putText(img, text, (55, 115),
                cv2.FONT_HERSHEY_SIMPLEX,
                2, bg_color, 4)

    cv2.imwrite(f"icons/{filename}", img)

# Create icons
create_icon("C", (0, 140, 255), "chrome.png")
create_icon("N", (0, 200, 0), "notepad.png")
create_icon("CA", (200, 200, 0), "calculator.png")

print("✅ Icons generated successfully!")
