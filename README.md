# Real-Time Face Recognition

A Python-based application that uses OpenCV to detect faces in real-time through your computer's webcam.

## Features
- Real-time face detection using Haar Cascades.
- Cross-platform support for Windows (DirectShow).
- On-screen instructions for easy navigation.
- Simple exit controls (Press 'Q', 'X', or 'ESC').

## Prerequisites
- Python 3.6 or higher.
- A functional webcam.

## Installation

1.  **Clone or navigate to the project folder:**
    ```powershell
    cd d:\FaceRecogination
    ```

2.  **Install requirements:**
    ```powershell
    pip install opencv-python
    ```

## How to Run

Run the script using the Python interpreter:
```powershell
python face_detection.py
```

## Controls
- **Q**: Exit the program.
- **X**: Exit the program.
- **ESC**: Exit the program.

## Troubleshooting

### "Could not open webcam" / Error Code 0xA00F4244
If the program fails to open the camera, follow these steps:

1.  **Check Physical Shutter**: Ensure the webcam lens is not physically covered.
2.  **Keyboard Shortcut**: Many laptops (like MSI, Lenovo, ASUS) have a key to disable the camera (e.g., `Fn + F6` or `F10`).
3.  **Windows Privacy**: Go to **Settings > Privacy & security > Camera** and ensure "Camera access" is turned on.
4.  **Device Manager**: Ensure the camera is enabled under the "Cameras" section.

---
Created by Salman Sadiq
