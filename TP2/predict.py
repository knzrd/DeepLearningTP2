from ultralytics import YOLO

model = YOLO("runs/detect/train/weights/best.pt")

results = model.predict(
    source="/home/zrid/Téléchargements/book/TP2/raw_dataset/book_tiplouf_zrid_nouiga/obj_train_data/tiplouf_frame_000002.jpg",
    conf=0.25,
    save=True,
    show=True
)