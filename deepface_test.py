import cv2
from deepface import DeepFace

# Open webcam
cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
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

    try:
        # Run DeepFace emotion analysis
        result = DeepFace.analyze(frame, actions=["emotion"], enforce_detection=False)
        dominant_emotion = result[0]["dominant_emotion"]

        # Display the result on the frame
        cv2.putText(
            frame,
            f"Emotion: {dominant_emotion}",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2,
        )

        print("Detected emotion:", dominant_emotion)

    except Exception as e:
        print("⚠️ DeepFace error:", e)

    # Show the video feed
    cv2.imshow("Emotion Detector", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
