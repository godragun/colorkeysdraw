# Hand-Controlled Virtual Drawing Canvas

![Demo Preview](demo.gif) *(replace with your actual demo gif)*

A Python application that lets you draw in the air using hand gestures, with color selection via an on-screen palette.

## Features ✨
- 🎨 6-color palette selection using pinch gesture
- ✍️ Real-time drawing with index finger
- 🖐️ Hand landmark visualization
- 🧹 Clear canvas with 'c' key
- 🔄 Smooth drawing experience (15-30 FPS)

## Installation 🛠️
1. Install Python 3.7+
2. Install dependencies:
```bash
pip install opencv-python mediapipe numpy
Usage 🚀
bash
python hand_drawing.py
Controls:

Pinch thumb and index finger over a color square to select color

Move pinched hand to draw in the air

Press 'c' to clear the canvas

Press 'q' to quit
