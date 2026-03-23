# 🎨 AI Virtual Painter using Hand Gesture Recognition

## 📌 Overview

This project is a real-time computer vision application that allows users to draw on the screen using hand gestures captured through a webcam. It eliminates the need for physical input devices like a mouse or touchscreen by using AI-based hand tracking.

---

## 🚀 Features

* ✋ Real-time hand detection and tracking
* ✍️ Draw using index finger movement
* 🎨 Multiple color selection options
* 🧽 Clear canvas using virtual button
* ⚡ Smooth and responsive drawing experience

---

## 🧠 Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy

---

## ⚙️ How It Works

1. The webcam captures live video frames.
2. Frames are converted from BGR to RGB format.
3. MediaPipe detects the hand and identifies 21 landmarks.
4. The index finger tip is tracked to determine drawing position.
5. If the index finger is raised, drawing is enabled.
6. Touching the top panel allows color selection.
7. Touching the "CLEAR" button resets the canvas.
8. The drawing canvas is merged with the video feed for display.

---

## 📂 Project Structure

```
hand-gesture-project/
│── hand_gestures.py
│── README.md
│── requirements.txt
```

---

## ▶️ How to Run

1. Install dependencies:

```
pip install opencv-python mediapipe numpy
```

2. Run the project:

```
python hand_gestures.py
```

---

## 🎮 Controls

* ☝️ Raise index finger → Draw
* 👆 Move finger → Draw on screen
* 🎨 Touch color boxes → Change color
* 🧽 Touch CLEAR button → Clear screen
* ⛔ Press ESC → Exit

---

## 📸 Output

The application opens a webcam window where users can draw in the air using their hand gestures.

---

## 💡 Future Improvements

* Add eraser tool
* Add brush size control
