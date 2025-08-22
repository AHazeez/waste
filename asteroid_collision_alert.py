import cv2
import pyttsx3
import time

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Load sample video
cap = cv2.VideoCapture('space_scene_sample.mp4')

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Simulate asteroid detection at specific frame number
    current_frame = int(cap.get(cv2.CAP_PROP_POS_FRAMES))
    if current_frame == 150:
        cv2.putText(frame, "ASTEROID COLLISION DETECTED!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
        engine.say("Warning! Asteroid collision detected. Taking immediate action.")
        engine.runAndWait()
        time.sleep(1)

    cv2.imshow("Space Alert System", frame)
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
