import cv2
import numpy as np

camera = cv2.VideoCapture(0)
while True:
    ret, frame = camera.read()

    
    
    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) == ord('q'):
        break

camera.release()
camera.destroyAllWindows()
