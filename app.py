import tkinter as tk
from tkinter import filedialog
import cv2
import time
from detector import ObjectDetector
from utils import resize_frame, show_fps

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Object Detection & Tracking")
        self.detector = ObjectDetector()

        tk.Button(root, text="Webcam", command=self.webcam).pack(pady=10)
        tk.Button(root, text="Video", command=self.video).pack(pady=10)
        tk.Button(root, text="Image", command=self.image).pack(pady=10)

    def webcam(self):
        self.run(0)

    def video(self):
        path = filedialog.askopenfilename()
        if path:
            self.run(path)

    def image(self):
        path = filedialog.askopenfilename()
        if path:
            frame = cv2.imread(path)
            tracked = self.detector.detect(frame)
            frame, _ = self.detector.draw(frame, tracked)
            cv2.imshow("Image", frame)
            cv2.waitKey(0)

    def run(self, source):
        cap = cv2.VideoCapture(source)
        prev_time = 0

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = resize_frame(frame)
            tracked = self.detector.detect(frame)
            frame, counts = self.detector.draw(frame, tracked)

            curr_time = time.time()
            fps = 1 / (curr_time - prev_time) if prev_time else 0
            prev_time = curr_time

            show_fps(frame, fps)

            cv2.imshow("Detection", frame)
            if cv2.waitKey(1) == 27:
                break

        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
