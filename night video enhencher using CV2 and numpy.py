import numpy as np
import cv2

cap = cv2.VideoCapture('/home/kakon/Downloads/Telegram Desktop/night video.mp4')
while cap.isOpened():
    ret,frame = cap.read()

    if not ret:
        break;
   
    width = 480
    height = 300
    frameresized = cv2.resize(frame,(width,height))

    #denoising
    denoised_frame = cv2.fastNlMeansDenoisingColored(frameresized, None, h=10, templateWindowSize=7, searchWindowSize=21)

    alpha = 1.4
    beta = 40
    enhanced_frame = cv2.convertScaleAbs(denoised_frame, alpha=alpha, beta=beta)

    cv2.imshow('Original Night Video:', frameresized)
    cv2.imshow('Enhenced video:', enhanced_frame)

    cv2.moveWindow('Original Night Video:', 50, 100)
    cv2.moveWindow('Enhenced video:', 710, 100)

    if cv2.waitKey(25) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()