import os
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import urllib.request

# ----------------- Model -----------------
MODEL_URL = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
MODEL_PATH = "hand_landmarker.task"
if not os.path.exists(MODEL_PATH):
    print("Downloading model...")
    urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
    print("Downloaded.")

base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
options = vision.HandLandmarkerOptions(base_options=base_options, num_hands=1)
detector = vision.HandLandmarker.create_from_options(options)

# ----------------- Simplified Maze -----------------
# 1 = wall, 0 = space
labirent = [
    [1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,1,1,1,0,0,1],
    [1,0,1,0,0,0,0,0,1,0,0,1],
    [1,0,1,0,1,1,1,0,1,1,0,1],
    [1,0,0,0,1,0,0,0,0,1,0,1],
    [1,1,1,0,1,0,1,1,0,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1]
]

ROWS = len(labirent)
COLS = len(labirent[0])
CELL_SIZE = 50
START_POS = (1,1)
END_POS = (7,10)
top_pos = list(START_POS)

# ----------------- Helper Functions -----------------
def draw_labirent(frame):
    overlay = frame.copy()
    for i in range(ROWS):
        for j in range(COLS):
            x = j*CELL_SIZE
            y = i*CELL_SIZE
            if labirent[i][j]==1:
                # Solid red walls
                cv2.rectangle(overlay, (x, y), (x+CELL_SIZE, y+CELL_SIZE), (0,0,255), -1)
    # End position
    ex,ey = END_POS[1]*CELL_SIZE, END_POS[0]*CELL_SIZE
    cv2.rectangle(overlay,(ex,ey),(ex+CELL_SIZE,ey+CELL_SIZE),(0,255,0),-1)
    cv2.addWeighted(overlay,0.5,frame,0.5,0,frame)
    return frame

def collision(pos):
    i,j = pos
    if i<0 or i>=ROWS or j<0 or j>=COLS: return True
    return labirent[i][j]==1

# ----------------- Camera Loop -----------------
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret: break

    # Flip the frame horizontal
    frame = cv2.flip(frame, 1)

    height,width,_ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    result = detector.detect(mp_img)

    # Ball control with index finger tip
    if result.hand_landmarks:
        landmarks = result.hand_landmarks[0]
        index_tip = landmarks[8]  # index_finger_tip
        finger_x = int(index_tip.x * width)
        finger_y = int(index_tip.y * height)

        # Move ball slowly
        top_px = top_pos[1]*CELL_SIZE + CELL_SIZE//2
        top_py = top_pos[0]*CELL_SIZE + CELL_SIZE//2
        dx = dy = 0
        if finger_x > top_px + 10: dx=1
        elif finger_x < top_px -10: dx=-1
        if finger_y > top_py + 10: dy=1
        elif finger_y < top_py -10: dy=-1

        new_pos = [top_pos[0]+dy, top_pos[1]+dx]
        if not collision(new_pos):
            top_pos = new_pos

    frame = draw_labirent(frame)
    # Ball
    cv2.circle(frame,(top_pos[1]*CELL_SIZE+CELL_SIZE//2, top_pos[0]*CELL_SIZE+CELL_SIZE//2), CELL_SIZE//3,(255,0,0),-1)

    # Check for win
    if top_pos==list(END_POS):
        cv2.putText(frame,"Congrats! Finished.",(50,height//2),cv2.FONT_HERSHEY_SIMPLEX,1.5,(0,255,0),3)
        cv2.imshow('Hand Controlled Maze',frame)
        cv2.waitKey(3000)
        top_pos = list(START_POS)

    cv2.imshow('Hand Controlled Maze',frame)
    if cv2.waitKey(1) & 0xFF==27: break

cap.release()
cv2.destroyAllWindows()
