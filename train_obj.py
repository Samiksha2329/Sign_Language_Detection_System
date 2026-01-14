import os
import pickle
import cv2
import mediapipe as mp
import matplotlib.pyplot as plt
from pathlib import Path
from os import listdir



holistic_model = mp_holistic.Holistic(
    min_detection_confidence=0.5,

)

mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles
mp_hands = mp.solutions.hands

hands = mp_hands.Hands( min_detection_confidence=0.3)
# hands = mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.3)
DATA_DIR='./data'

data=[]
labels=[]
for dir_ in os.listdir(DATA_DIR):

        data_aux = []

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        results = hands.process(img_rgb)
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y

                    data_aux.append(x)
                    data_aux.append(y)

        data.append(data_aux)
        labels.append(dir_)

f = open('data.pickle', 'wb')
pickle.dump({'data': data, 'labels': labels}, f)
