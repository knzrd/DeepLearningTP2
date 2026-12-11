import cv2
from ultralytics import YOLO

cap = cv2.VideoCapture('../raw_dataset_ana.mp4')
cv2.namedWindow('Détection', cv2.WINDOW_NORMAL)

while True:
    ret, frame = cap.read()
    if not ret:  
        break 

    cv2.imshow('Détection', frame)
    
    # Attendre 30 ms entre les frames et quitter si 'q' est pressé
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break 

cap.release()
cv2.destroyAllWindows()