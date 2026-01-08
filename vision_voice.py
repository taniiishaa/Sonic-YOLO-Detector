import cv2
import pyttsx3
from ultralytics import YOLO
import time

# Load YOLOv8 pretrained model
model = YOLO('yolov8n.pt')  # Small, fast model
class_names = model.names

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speaking rate

# Open webcam
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

# To prevent repeating the same speech constantly
spoken_objects = {}
speak_interval = 5  # seconds
conf_threshold = 0.5

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    frame = cv2.flip(frame, 1) # Mirror the view
    
    # Run YOLOv8 inference
    results = model.predict(source=frame, conf=conf_threshold, stream=True)
    current_time = time.time()
    detected_labels = []

    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            label = f"{class_names[cls_id]} {conf:.2f}"
            
            # Get coordinates
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            
            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 4)
            
            # Draw label
            cv2.putText(frame, label, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 4)
            
            # Add label for speaking
            detected_labels.append(class_names[cls_id])

    # Speak detected objects
    for obj in set(detected_labels):
        last_spoken = spoken_objects.get(obj, 0)
        if current_time - last_spoken > speak_interval:
            engine.say(f"{obj} detected")
            engine.runAndWait()
            spoken_objects[obj] = current_time

    cv2.imshow("HD Live Detection (YOLOv8 with Voice)", frame)
    
    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()