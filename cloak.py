import cv2
import numpy as np
import threading
import speech_recognition as sr

cloak_enabled = False

# Voice listener thread
def listen_for_voice():
    global cloak_enabled
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        recognizer.adjust_for_ambient_noise(source)

    print("[Voice] Say 'cloak on' or 'cloak off'...")

    while True:
        with mic as source:
            audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio).lower()
            if "on" in command:
                cloak_enabled = True
                print("[Voice] Cloak ENABLED")
            elif "off" in command:
                cloak_enabled = False
                print("[Voice] Cloak DISABLED")
        except:
            pass

# Start voice thread
voice_thread = threading.Thread(target=listen_for_voice, daemon=True)
voice_thread.start()

# OpenCV setup
cap = cv2.VideoCapture(0)

print("[INFO] Capturing background...")
for i in range(60):
    ret, bg = cap.read()
    if not ret:
        continue
    bg = cv2.flip(bg, 1)
print("[INFO] Background captured.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Red HSV mask
    lower_red1 = np.array([0, 70, 50])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 70, 50])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    red_mask = mask1 + mask2

    red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations=2)
    red_mask = cv2.dilate(red_mask, np.ones((3, 3), np.uint8), iterations=1)
    inverse = cv2.bitwise_not(red_mask)

    if cloak_enabled:
        cloak_area = cv2.bitwise_and(bg, bg, mask=red_mask)
        rest = cv2.bitwise_and(frame, frame, mask=inverse)
        final = cv2.addWeighted(cloak_area, 1, rest, 1, 0)
    else:
        final = frame.copy()

    cv2.putText(final, f"Cloak: {'ON' if cloak_enabled else 'OFF'}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    cv2.imshow("Invisibility Cloak", final)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
