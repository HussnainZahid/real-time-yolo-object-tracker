import cv2

def resize_frame(frame):
    return cv2.resize(frame, (640, 480))

def show_fps(frame, fps):
    cv2.putText(frame, f"FPS: {int(fps)}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)
