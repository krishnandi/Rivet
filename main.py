from tracking import get_blink_ratio, get_gaze_direction
from scoring import calculate_focus_score
from ui import draw_ui
from ultralytics import YOLO
import cv2
import mediapipe as mp

PHONE_CONFIDENCE_THRESHOLD = 0.50

# Create a Face Mesh detector with refined iris landmarks.
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

model = YOLO("yolov8n.pt")  # Use yolov8s.pt for higher accuracy at lower speed.

cap = cv2.VideoCapture(0)

blink_count = 0
frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    face_results = face_mesh.process(rgb_frame)

    if face_results.multi_face_landmarks:
        landmarks = face_results.multi_face_landmarks[0]
        blink_ratio = get_blink_ratio(landmarks, frame.shape)
        gaze_direction = get_gaze_direction(landmarks, frame.shape)

        score, distracted = calculate_focus_score(blink_ratio, gaze_direction)
        frame = draw_ui(frame, score, blink_ratio, gaze_direction, distracted)

    phone_detected = False
    detection_results = model(
        frame,
        conf=PHONE_CONFIDENCE_THRESHOLD,
        augment=True,
        verbose=False,
    )

    for detection_result in detection_results:
        for box in detection_result.boxes:
            class_id = int(box.cls[0].item())
            label = model.names[class_id]
            confidence = float(box.conf[0].item())
            x1, y1, x2, y2 = (int(value) for value in box.xyxy[0].tolist())

            if label == "cell phone":
                phone_detected = True

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(
                frame,
                f"{label} {confidence:.0%}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2,
            )

    if phone_detected:
        cv2.putText(
            frame,
            "ALERT: PHONE DETECTED!",
            (50, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.2,
            (0, 0, 255),
            3,
        )

    cv2.imshow("Real-time Concentration Tracker", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()