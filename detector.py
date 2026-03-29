import cv2
from ultralytics import YOLO
import torch
from config import MODEL_PATH, CONFIDENCE_THRESHOLD, CLASSES, AUTO_DEVICE


class ObjectDetector:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() and AUTO_DEVICE else "cpu"
        print(f"Using device: {self.device} | Model: YOLO26n (best CPU performance 2026)")

        self.model = YOLO(MODEL_PATH)
        self.model.to(self.device)
        self.model.fuse()

        # Pre-compute name → ID mapping (this fixes the no-box bug)
        self.name_to_id = {v: k for k, v in self.model.names.items()}

    def detect(self, frame):
        # Convert class names to IDs correctly
        classes_param = None
        if CLASSES:
            classes_param = [
                self.name_to_id[name]
                for name in CLASSES
                if name in self.name_to_id
            ]

        # Real tracking (now works + faster settings)
        results = self.model.track(
            frame,
            persist=True,               # keeps IDs across frames
            conf=CONFIDENCE_THRESHOLD,
            classes=classes_param,
            device=self.device,
            tracker="botsort.yaml",
            imgsz=640,                  # explicit for speed
            augment=False,              # faster inference
            verbose=False
        )[0]

        return results

    def draw(self, frame, results):
        counts = {}  # per-class count

        if not results.boxes:
            return frame, counts

        for box in results.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            track_id = int(box.id[0]) if box.id is not None else 0
            cls_id = int(box.cls[0])
            label = self.model.names[cls_id]

            # Exactly what you asked for: "person 1", "cell phone 3", "laptop 5", etc.
            display_text = f"{label} {track_id}"

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, display_text, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

            counts[label] = counts.get(label, 0) + 1

        return frame, counts