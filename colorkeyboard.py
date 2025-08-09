import cv2
import mediapipe as mp
import numpy as np

# Define 6 colors and their positions (squares at top)
COLORS = [
    (255, 0, 0),    # Blue
    (0, 255, 0),    # Green
    (0, 0, 255),    # Red
    (0, 255, 255),  # Yellow
    (255, 0, 255),  # Magenta
    (255, 255, 0)   # Cyan
]
COLOR_NAMES = ['Blue', 'Green', 'Red', 'Yellow', 'Magenta', 'Cyan']
SQUARE_SIZE = 60
SQUARE_MARGIN = 20

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.7)

# Drawing canvas
canvas = None
selected_color = None

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    if canvas is None:
        canvas = np.zeros_like(frame)

    # Draw color squares
    color_positions = []
    for i, color in enumerate(COLORS):
        x1 = SQUARE_MARGIN + i * (SQUARE_SIZE + SQUARE_MARGIN)
        y1 = SQUARE_MARGIN
        x2 = x1 + SQUARE_SIZE
        y2 = y1 + SQUARE_SIZE
        color_positions.append((x1, y1, x2, y2))
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, -1)
        cv2.putText(frame, COLOR_NAMES[i], (x1, y2 + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        if selected_color == i:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255,255,255), 3)

    # Hand detection
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)
    index_tip = None
    thumb_tip = None
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            # Get index finger tip and thumb tip
            index_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
            thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
            ix, iy = int(index_tip.x * w), int(index_tip.y * h)
            tx, ty = int(thumb_tip.x * w), int(thumb_tip.y * h)
            # Check for pinch (distance threshold)
            if np.hypot(ix-tx, iy-ty) < 40:
                # Check if pinch is inside any color square
                for i, (x1, y1, x2, y2) in enumerate(color_positions):
                    if x1 < ix < x2 and y1 < iy < y2:
                        selected_color = i
            # Draw only if color selected and pinch is not on color squares
            elif selected_color is not None:
                if all(not (x1 < ix < x2 and y1 < iy < y2) for (x1, y1, x2, y2) in color_positions):
                    cv2.circle(canvas, (ix, iy), 8, COLORS[selected_color], -1)

    # Overlay canvas
    frame = cv2.addWeighted(frame, 0.7, canvas, 0.7, 0)
    cv2.imshow('Color Keyboard Drawing', frame)
    key = cv2.waitKey(1)
    if key & 0xFF == ord('q'):
        break
    elif key & 0xFF == ord('c'):
        canvas = np.zeros_like(frame)
        selected_color = None

cap.release()
cv2.destroyAllWindows()
