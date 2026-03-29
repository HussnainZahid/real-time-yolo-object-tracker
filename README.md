# Real-Time YOLO Object Detector & Tracker

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![YOLO](https://img.shields.io/badge/YOLO-26n-brightgreen)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

**A clean, fast, and accurate real-time object detection and tracking desktop application** built with the latest YOLO26n model (best CPU performance in 2026), BoTSORT tracker, OpenCV, and a simple Tkinter GUI.

Supports **Webcam**, **Video files**, and **Single Image** modes with persistent object IDs and human-readable class labels (e.g., `person 7`, `cell phone 3`, `laptop 12`).

---

## ✨ Features

| Feature | Details |
|---|---|
| 🚀 Best-in-class CPU performance | Powered by **YOLO26n** — 43% faster than YOLOv8n/v11n with higher accuracy |
| 🎯 Real multi-object tracking | BoTSORT tracker with persistent IDs (no flickering) |
| 🏷️ Human-readable labels | Shows class name + track ID (`person 5`, `chair 2`, etc.) |
| 📦 40+ common classes | Person, laptop, cell phone, chair, car, bottle, TV, keyboard, and more |
| 📷 Three input modes | Webcam (real-time), Video file, and Image |
| 🖥️ Lightweight & clean UI | Built with Tkinter + OpenCV |
| ⏱️ FPS counter | Real-time performance feedback |
| ⚙️ Easy configuration | All settings in one `config.py` file |
| 💻 CPU & GPU ready | Auto-detects CUDA; falls back to CPU gracefully |

---

## 📸 Screenshot

![App Screenshot](./images/screenshot.png)

> *Replace with your own screenshot after first run.*

---

## 🛠 Tech Stack

- **[YOLO26n](https://github.com/ultralytics/ultralytics)** – Ultralytics' fastest nano model; optimised for CPU inference in 2026
- **BoTSORT** – State-of-the-art multi-object tracker with appearance re-identification
- **[OpenCV](https://opencv.org/)** – Video/image capture, processing, and rendering
- **[Tkinter](https://docs.python.org/3/library/tkinter.html)** – Lightweight built-in Python GUI toolkit
- **[PyTorch](https://pytorch.org/)** – Backend inference engine (CPU & CUDA)

---

## 📋 Requirements

- Python 3.10 or higher
- A working webcam (for live mode) or a video/image file
- ~500 MB disk space (model weights downloaded on first run)
- No GPU required — runs well on a modern laptop CPU

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/real-time-yolo-object-tracker.git
cd real-time-yolo-object-tracker
```

### 2. Create and activate a virtual environment *(recommended)*

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

> **Note:** On the first run, `yolo26n.pt` (~6 MB) will be downloaded automatically from the Ultralytics model hub. An internet connection is required only for this initial download.

---

## 🎮 Usage

Launch the application with:

```bash
python app.py
```

### Input Modes

| Button | Description |
|---|---|
| **Webcam** | Opens your default camera for live detection and tracking |
| **Video** | Opens a file dialog — select any `.mp4`, `.avi`, `.mov`, or `.mkv` file |
| **Image** | Opens a file dialog — select a `.jpg`, `.jpeg`, `.png`, or `.bmp` image; detection result is displayed and held until dismissed |

### Controls

| Key | Action |
|---|---|
| `ESC` | Exit the current detection window |
| `Q` | Quit the application entirely |

---

## ⚙️ Configuration

All settings live in **`config.py`** — no digging through source code required.

```python
# config.py

MODEL_PATH = "yolo26n.pt"         # Path to model weights
CONFIDENCE_THRESHOLD = 0.4        # Minimum detection confidence (0.0–1.0)
IOU_THRESHOLD = 0.45              # NMS IoU threshold
IMG_SIZE = 640                    # Inference resolution (lower = faster)
AUTO_DEVICE = True                # True = auto-detect CUDA; False = force CPU

# Restrict detection to specific classes (set to None to detect all 80 COCO classes)
CLASSES = [
    "person", "bicycle", "car", "motorcycle", "bus", "truck",
    "bird", "cat", "dog", "horse", "sheep", "cow",
    "backpack", "umbrella", "handbag", "suitcase",
    "bottle", "wine glass", "cup", "fork", "knife", "spoon", "bowl",
    "banana", "apple", "orange", "broccoli", "carrot", "pizza",
    "chair", "couch", "bed", "dining table", "tv", "laptop",
    "mouse", "keyboard", "cell phone", "book", "clock"
]
```

**Common tweaks:**

- **Lower `CONFIDENCE_THRESHOLD`** (e.g., `0.25`) to catch more objects; raise it to reduce false positives.
- **Reduce `IMG_SIZE`** to `320` for a significant FPS boost on slower hardware.
- **Set `CLASSES = None`** to enable all 80 standard COCO classes.

---

## 📁 Project Structure

```
real-time-yolo-object-tracker/
│
├── app.py              # Main Tkinter application & UI logic
├── config.py           # All user-configurable settings
├── detector.py         # YOLO26n inference + BoTSORT tracking logic
├── utils.py            # Frame resize, FPS counter, label drawing helpers
│
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── LICENSE             # MIT License
└── screenshot.png      # App screenshot (optional)
```

---

## ⚡ Performance

Performance measured on a mid-range laptop CPU (Intel Core i5, no GPU):

| Resolution | Model | Tracker | Approx. FPS |
|---|---|---|---|
| 640 × 480 | YOLO26n | BoTSORT | 20 – 40+ |
| 320 × 240 | YOLO26n | BoTSORT | 50 – 80+ |

- Persistent tracking with **no ID flickering** thanks to BoTSORT's appearance features
- `augment=False` and `imgsz=640` kept as defaults for optimal speed/accuracy balance

### Optional: OpenVINO Export (2–3× CPU speedup)

For even higher throughput on Intel CPUs, you can export the model to OpenVINO format:

```bash
yolo export model=yolo26n.pt format=openvino
```

Then update `config.py`:

```python
MODEL_PATH = "yolo26n_openvino_model/"
```

> Full export and setup instructions are available on request or in the [Ultralytics export docs](https://docs.ultralytics.com/modes/export/).

---

## 🧩 Dependencies

```
ultralytics>=8.3.0
opencv-python>=4.9.0
torch>=2.2.0
torchvision>=0.17.0
numpy>=1.26.0
```

Install all at once:

```bash
pip install -r requirements.txt
```

---

## 🤝 Contributing

Contributions are welcome! Here are some ideas:

- 📊 Per-class object count overlay
- 🎥 Output video recording with bounding boxes
- 🖼️ Gallery / history mode for image detections
- 📱 RTSP / IP camera stream support
- 🔄 Support for newer YOLO model versions

### How to contribute

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "feat: add your feature"`
4. Push to the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

Please follow the existing code style and include a brief description of your changes in the PR.

---

## 🐛 Troubleshooting

| Problem | Fix |
|---|---|
| `No module named 'ultralytics'` | Run `pip install -r requirements.txt` inside your virtual environment |
| Webcam not opening | Check that no other app is using the camera; try changing the device index in `app.py` |
| Very low FPS | Lower `IMG_SIZE` to `320` in `config.py`, or set `CLASSES` to a smaller subset |
| CUDA not detected | Ensure PyTorch is installed with CUDA support matching your driver version |
| Model not downloading | Check your internet connection; or manually place `yolo26n.pt` in the project root |

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for full details.

---

## 🙏 Acknowledgments

- [**Ultralytics**](https://github.com/ultralytics/ultralytics) for the YOLO26n model architecture and first-class tracking support
- [**BoTSORT**](https://github.com/NirAharon/BoT-SORT) authors for the robust multi-object tracker
- The [**OpenCV**](https://opencv.org/) and [**Python**](https://www.python.org/) open-source communities

---

<p align="center">Made with ❤️ for fast, accurate, and easy-to-use object detection & tracking</p>
