import cv2
import numpy as np
import os

if not os.path.exists("slides"):
    os.makedirs("slides")

colors = [
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (255, 255, 0),
    (255, 0, 255)
]

for i in range(5):
    slide = np.zeros((600, 800, 3), dtype=np.uint8)
    slide[:] = colors[i]

    cv2.putText(
        slide,
        f"Slide {i+1}",
        (250, 300),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (255, 255, 255),
        4
    )

    cv2.imwrite(f"slides/{i+1}.jpg", slide)

print("Slides created successfully!")
