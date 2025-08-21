import cv2

# Try explicitly setting backend to AVFoundation (macOS default)
cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

# Optionally set resolution (helps avoid black screen on some Macs)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not cap.isOpened():
    print("❌ Cannot open camera")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame")
        break

    # Show video feed
    cv2.imshow("MacBook Camera Test", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
