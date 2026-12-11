from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model.train(data="/home/zrid/Téléchargements/book/TP2/data.yaml", epochs=5, imgsz=640)

